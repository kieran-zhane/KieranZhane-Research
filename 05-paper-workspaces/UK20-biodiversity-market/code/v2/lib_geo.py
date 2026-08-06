"""UK-20 v2: the paper's internal shared geography build, made sweepable.

The Poly class, the neighbour hash and required_tier are lifted unchanged from
code/09_ladder_attack.py.  The only additions are the parameters the A5 grid
calls for: the NCA membership rule, the neighbour vertex tolerance and the tier
imputation statistic.  Defaults reproduce the paper.
"""
import collections
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"


class Poly:
    """Even-odd ray cast over Esri JSON rings in EPSG:27700 (09_ladder_attack.py)."""

    def __init__(self, feats, code_field, name_field):
        self.codes, self.names, self.rings, bb = [], [], [], []
        for f in feats:
            rings = [np.asarray(r, float) for r in f["geometry"]["rings"]]
            pts = np.vstack(rings)
            bb.append([pts[:, 0].min(), pts[:, 0].max(), pts[:, 1].min(), pts[:, 1].max()])
            self.codes.append(f["attributes"][code_field])
            self.names.append(f["attributes"][name_field])
            self.rings.append(rings)
        self.bb = np.asarray(bb)

    @staticmethod
    def _in_ring(x, y, ring):
        xs, ys = ring[:, 0], ring[:, 1]
        x1, y1, x2, y2 = xs[:-1], ys[:-1], xs[1:], ys[1:]
        cross = (y1 > y) != (y2 > y)
        if not cross.any():
            return False
        with np.errstate(divide="ignore", invalid="ignore"):
            xint = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
        return bool((cross & (x < xint)).sum() % 2)

    def locate(self, x, y):
        cand = np.where((self.bb[:, 0] <= x) & (x <= self.bb[:, 1]) &
                        (self.bb[:, 2] <= y) & (y <= self.bb[:, 3]))[0]
        for i in cand:
            odd = 0
            for ring in self.rings[i]:
                odd ^= int(self._in_ring(x, y, ring))
            if odd:
                return int(i)
        return -1

    def neighbours(self, tol):
        cell = collections.defaultdict(set)
        for i, rings in enumerate(self.rings):
            for r in rings:
                for cx, cy in np.unique(np.floor(r / tol).astype(int), axis=0):
                    for dx in (-1, 0, 1):
                        for dy in (-1, 0, 1):
                            cell[(cx + dx, cy + dy)].add(i)
        nb = collections.defaultdict(set)
        for _, s in cell.items():
            if len(s) < 2:
                continue
            s = sorted(s)
            for a in range(len(s)):
                for b in range(a + 1, len(s)):
                    nb[s[a]].add(s[b])
                    nb[s[b]].add(s[a])
        return nb


class Geo:
    """Everything geo_tiers.parquet depends on, built once and reused."""

    def __init__(self):
        self.NCA = Poly(json.load(open(RAW / "nca_england_27700.json"))["features"],
                        "JCACODE", "JCANAME")
        self.LAD = Poly(json.load(open(RAW / "lad24_bgc_27700.json"))["features"],
                        "LAD24CD", "LAD24NM")
        self.allocs = pd.read_parquet(PROC / "allocations.parquet")
        # gain-site NCA by point in polygon
        self.site_nca = {}
        seen = self.allocs.drop_duplicates("ref")
        for r in seen.itertuples():
            if not np.isfinite(r.site_e):
                continue
            i = self.NCA.locate(float(r.site_e), float(r.site_n))
            if i >= 0:
                self.site_nca[r.ref] = self.NCA.codes[i]
        # LSOA population-weighted centroid -> NCA, kept as counts per district
        lsoa = pd.read_parquet(PROC / "lsoa_imd.parquet")
        pwc = json.load(open(RAW / "lsoa11_pwc_27700.json"))
        xy = {f["attributes"]["lsoa11cd"]: (f["geometry"]["x"], f["geometry"]["y"])
              for f in pwc["features"] if f.get("geometry")}
        cnt = collections.defaultdict(collections.Counter)
        for r in lsoa.itertuples():
            p = xy.get(r.lsoa11cd)
            if not p:
                continue
            i = self.NCA.locate(*p)
            if i >= 0:
                cnt[r.lad24cd][self.NCA.codes[i]] += 1
        self.centroid_counts = {k: dict(v) for k, v in cnt.items()}
        self._nb_cache = {}
        self._intersect = None

    # ---------------- neighbour relations ---------------- #
    def nb(self, lad_tol, nca_tol):
        key = (lad_tol, nca_tol)
        if key not in self._nb_cache:
            li = self.LAD.neighbours(float(lad_tol))
            ni = self.NCA.neighbours(float(nca_tol))
            self._nb_cache[key] = (
                {self.LAD.codes[i]: {self.LAD.codes[j] for j in v} for i, v in li.items()},
                {self.NCA.codes[i]: {self.NCA.codes[j] for j in v} for i, v in ni.items()})
        return self._nb_cache[key]

    # ---------------- NCA membership rules ---------------- #
    def intersect_sets(self, step=2000.0):
        """Any NCA whose polygon intersects the district polygon, approximated by
        a regular `step`-metre lattice of points inside the district."""
        if self._intersect is not None:
            return self._intersect
        out = {}
        for di, code in enumerate(self.LAD.codes):
            if not str(code).startswith("E"):
                continue
            x0, x1, y0, y1 = self.LAD.bb[di]
            xs = np.arange(x0 + step / 2, x1 + step, step)
            ys = np.arange(y0 + step / 2, y1 + step, step)
            s = set()
            for x in xs:
                for y in ys:
                    odd = 0
                    for ring in self.LAD.rings[di]:
                        odd ^= int(self.LAD._in_ring(x, y, ring))
                    if not odd:
                        continue
                    i = self.NCA.locate(float(x), float(y))
                    if i >= 0:
                        s.add(self.NCA.codes[i])
            if s:
                out[code] = s
        self._intersect = out
        return out

    def lad_ncas(self, rule):
        cc = self.centroid_counts
        if rule == "min1":
            return {k: set(v) for k, v in cc.items()}
        if rule == "modal":
            return {k: {max(v, key=lambda c: (v[c], c))} for k, v in cc.items() if v}
        if rule.startswith("mink"):
            k = int(rule[4:])
            out = {}
            for d, v in cc.items():
                s = {c for c, n in v.items() if n >= k}
                if not s:
                    s = {max(v, key=lambda c: (v[c], c))}
                out[d] = s
            return out
        if rule == "intersect":
            return {k: set(v) for k, v in self.intersect_sets().items()}
        raise ValueError(rule)

    def k_percentiles(self):
        n = [sum(v.values()) for v in self.centroid_counts.values()]
        return [max(1, int(round(np.percentile(n, q)))) for q in (25, 50, 75)]


def required_tier_fn(lad_ncas, lad_nb, nca_nb):
    def required_tier(orig_cd, dest_cd, dest_nca):
        if not isinstance(orig_cd, str) or not isinstance(dest_cd, str):
            return np.nan
        if orig_cd == dest_cd:
            return 1.0
        on = lad_ncas.get(orig_cd, set())
        if dest_nca and dest_nca in on:
            return 1.0
        if dest_cd in lad_nb.get(orig_cd, set()):
            return 0.75
        if dest_nca and any(dest_nca in nca_nb.get(a, set()) for a in on):
            return 0.75
        return 0.5
    return required_tier
