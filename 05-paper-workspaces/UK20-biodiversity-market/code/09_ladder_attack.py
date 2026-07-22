"""UK20 / SUS-1  G2 REDESIGN, step 2: attack the headline before defending it.

Headline under attack, named in 08_ladder.py before any of this was written:

    H = the credited-unit-weighted mean statutory spatial risk multiplier of the
        realised off-site biodiversity market, recovered from the register's own
        unit arithmetic.

The two most obvious confounds in this data set, and nothing else, are put to it.

ATTACK 1  THE LADDER IS AN ARTEFACT OF A FLEXIBLE FIT.
  Three rungs and a free density per parcel is a lot of freedom against numbers
  the register prints to two decimal places.  If a permutation of the data fits
  as well, or if any three-rung ladder fits as well as the statutory one, then H
  is measuring the estimator and not the market.
    1a  permutation placebo: shuffle allocations across parcels, refit, compare
        the exact-reproduction rate.  200 draws, SEED 0.
    1b  ladder profile: refit with {1, x, y} on a grid of x and y and see where
        the reproduction rate peaks.  The statutory pair is 0.75 and 0.50.
    1c  rounding: restrict to allocations whose printed precision leaves less
        than 1 per cent relative uncertainty, and refit.
    1d  rung necessity: refit with {1}, with {1, 0.75}, with {1, 0.5}.

ATTACK 2  THE RECOVERED QUANTITY IS NOT THE SPATIAL MULTIPLIER, OR THE RESOLVED
          SAMPLE IS SELECTED.
  Within-parcel variation in units per hectare could come from something else
  buyer-specific, most plausibly the metric's temporal discount for habitat
  created in advance, and the half of the register that resolves may not look
  like the half that does not.
    2a  the hard falsification: where the gain site lies inside the buyer's own
        district the statute forces m = 1.00.  Recovered m must agree.
    2b  full three-tier concordance against the statutory geographic rule, using
        National Character Areas and neighbour relations built here.
    2c  distance gradient: a spatial multiplier must fall with distance; a
        temporal artefact need not.
    2d  selection: coverage and H by allocation size, broker, distance; H on
        informative parcels only; bounds on H over the unresolved remainder.

Writes results/ladder_attack.json and data/processed/geo_tiers.parquet.
"""
import collections
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RES = ROOT / "results"
t0 = time.time()
out = {}

U_HALF, H_HALF = 0.005, 0.00005
STATUTORY = np.array([1.0, 0.75, 0.5])

full = json.load(open(RAW / "bng_sites_full.json"))
res = pd.read_parquet(PROC / "ladder.parquet")
A = pd.read_parquet(PROC / "ladder_all.parquet")
allocs = pd.read_parquet(PROC / "allocations.parquet")
lads = pd.read_parquet(PROC / "lads.parquet")
head = json.loads((RES / "ladder.json").read_text())
H0 = head["headline_H"]
print(f"headline under attack: H = {H0:.4f}  premium {head['headline_premium']:.4f}\n")


def wmean(df):
    return float(np.sum(df.area_units * df.m) / np.sum(df.area_units))


def premium(df):
    return float(np.sum(df.area_units / df.m) / np.sum(df.area_units))


# --------------------------------------------------------------------------- #
# rebuild the single-parcel table (the estimator's identifying variation)
# --------------------------------------------------------------------------- #
rows = []
for s in full:
    for a in s.get("allocations") or []:
        ar = (a.get("habitats") or {}).get("areas") or []
        if len(ar) == 1 and float(a.get("areaUnits") or 0) > 0 and float(ar[0].get("size") or 0) > 0:
            rows.append({"ref": s["referenceNumber"], "dev_ref": a.get("developerReference"),
                         "parcel": ar[0]["habitatReference"],
                         "u": float(a["areaUnits"]), "h": float(ar[0]["size"])})
SP = pd.DataFrame(rows)
print(f"identifying sample: {len(SP)} single-parcel allocations, {SP.parcel.nunique()} parcels")


def fit_rate(sp, grid, u_half=U_HALF, h_half=H_HALF):
    """Share of allocations exactly reproducible by a common per-parcel density
    and some rung of `grid`, given the register's printed precision."""
    grid = np.asarray(sorted(grid, reverse=True), float)
    cov_n = tot = 0
    for _, sub in sp.groupby("parcel", sort=True):
        u = sub.u.to_numpy(float)
        h = sub.h.to_numpy(float)
        lo = ((u - u_half) / (h + h_half))[:, None] / grid[None, :]
        hi = ((u + u_half) / np.maximum(h - h_half, 1e-12))[:, None] / grid[None, :]
        ev = np.unique(np.concatenate([lo.ravel(), hi.ravel()]))
        cand = np.unique(np.concatenate([ev, (ev[:-1] + ev[1:]) / 2])) if len(ev) > 1 else ev
        best = 0
        for g in cand:
            c = int((((lo <= g) & (g <= hi)).any(axis=1)).sum())
            if c > best:
                best = c
        cov_n += best
        tot += len(sub)
    return cov_n / tot, tot


base_rate, ntot = fit_rate(SP, STATUTORY)
print(f"\nATTACK 1a  exact-reproduction rate on the statutory ladder: {base_rate:.4f} "
      f"({int(round(base_rate*ntot))} of {ntot})")
out["a1_base_rate"] = round(base_rate, 4)
out["a1_n"] = int(ntot)

rng = np.random.default_rng(SEED)
NPERM = 200
perm = np.empty(NPERM)
for b in range(NPERM):
    sh = SP.copy()
    idx = rng.permutation(len(sh))
    sh[["u", "h"]] = sh[["u", "h"]].to_numpy()[idx]     # move whole trades between parcels
    perm[b], _ = fit_rate(sh, STATUTORY)
p_perm = float((perm >= base_rate).mean())
print(f"           permutation placebo ({NPERM} draws): mean {perm.mean():.4f}, "
      f"p95 {np.percentile(perm,95):.4f}, max {perm.max():.4f}, p = {p_perm:.4f}")
out["a1_perm_mean"] = round(float(perm.mean()), 4)
out["a1_perm_p95"] = round(float(np.percentile(perm, 95)), 4)
out["a1_perm_max"] = round(float(perm.max()), 4)
out["a1_perm_p"] = p_perm
out["a1_perm_draws"] = NPERM

print("\nATTACK 1b  ladder profile, reproduction rate for {1, x, y}:")
prof = []
for x in [0.95, 0.90, 0.85, 0.80, 0.75, 0.70, 0.65, 0.60]:
    for y in [0.65, 0.60, 0.55, 0.50, 0.45, 0.40, 0.35]:
        if y >= x:
            continue
        r, _ = fit_rate(SP, [1.0, x, y])
        prof.append({"x": x, "y": y, "rate": round(r, 4)})
prof = pd.DataFrame(prof).sort_values("rate", ascending=False)
print(prof.head(8).to_string(index=False))
best = prof.iloc[0]
print(f"           statutory (0.75, 0.50) rate = "
      f"{float(prof[(prof.x==0.75)&(prof.y==0.5)].rate.iloc[0]):.4f}; "
      f"best on the grid = ({best.x}, {best.y}) at {best.rate:.4f}")
out["a1_profile_top8"] = prof.head(8).to_dict("records")
out["a1_profile_statutory_rate"] = float(prof[(prof.x == 0.75) & (prof.y == 0.5)].rate.iloc[0])
out["a1_profile_best"] = {"x": float(best.x), "y": float(best.y), "rate": float(best.rate)}
out["a1_profile_statutory_rank"] = int(
    (prof.rate > out["a1_profile_statutory_rate"]).sum() + 1)
out["a1_profile_cells"] = len(prof)

print("\nATTACK 1c  rounding: restrict to well-measured allocations")
SP["relprec"] = U_HALF / SP.u + H_HALF / SP.h
for thr in (0.05, 0.02, 0.01, 0.005):
    q = SP[SP.relprec < thr]
    if len(q) < 30:
        continue
    r, n = fit_rate(q, STATUTORY)
    pm = np.array([fit_rate(q.assign(**{"u": q.u.to_numpy()[i], "h": q.h.to_numpy()[i]}),
                            STATUTORY)[0]
                   for i in [rng.permutation(len(q)) for _ in range(40)]])
    print(f"           relative precision < {thr:.3f}: n = {n}, rate {r:.4f}, "
          f"placebo mean {pm.mean():.4f}")
    out[f"a1c_rate_{thr}"] = round(r, 4)
    out[f"a1c_n_{thr}"] = int(n)
    out[f"a1c_placebo_{thr}"] = round(float(pm.mean()), 4)

print("\nATTACK 1d  rung necessity")
for lab, grid in (("{1} only", [1.0]), ("{1, 0.75}", [1.0, 0.75]),
                  ("{1, 0.5}", [1.0, 0.5]), ("{1, 0.75, 0.5}", [1.0, 0.75, 0.5]),
                  ("{1, 0.75, 0.5, 0.25}", [1.0, 0.75, 0.5, 0.25])):
    r, _ = fit_rate(SP, grid)
    print(f"           {lab:24s} {r:.4f}")
    out[f"a1d_{lab}"] = round(r, 4)

# --------------------------------------------------------------------------- #
# ATTACK 2: geography.  Build NCA membership and neighbour relations.
# --------------------------------------------------------------------------- #
print("\nATTACK 2  the recovered quantity against the statutory geographic rule")


class Poly:
    """Even-odd ray cast over Esri JSON rings in EPSG:27700, plus a vertex grid
    for neighbour detection.  Pure Python and numpy, no geopandas, no pyproj."""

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
        """Two areas are neighbours if any pair of their boundary vertices lies
        within `tol` metres.  Vertices are hashed to a tol-sized grid first."""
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


nca_raw = json.load(open(RAW / "nca_england_27700.json"))
NCA = Poly(nca_raw["features"], "JCACODE", "JCANAME")
lad_raw = json.load(open(RAW / "lad24_bgc_27700.json"))
LAD = Poly(lad_raw["features"], "LAD24CD", "LAD24NM")
print(f"    {len(NCA.codes)} National Character Areas, {len(LAD.codes)} districts loaded")

lad_nb_i = LAD.neighbours(250.0)
nca_nb_i = NCA.neighbours(500.0)
lad_nb = {LAD.codes[i]: {LAD.codes[j] for j in v} for i, v in lad_nb_i.items()}
nca_nb = {NCA.codes[i]: {NCA.codes[j] for j in v} for i, v in nca_nb_i.items()}
eng = [c for c in LAD.codes if c.startswith("E")]
deg = [len(lad_nb.get(c, ())) for c in eng]
print(f"    district neighbour degree: mean {np.mean(deg):.2f}, median {np.median(deg):.0f}, "
      f"max {max(deg)}, isolated {sum(d==0 for d in deg)}")
print(f"    NCA neighbour degree: mean "
      f"{np.mean([len(nca_nb.get(c,())) for c in NCA.codes]):.2f}")
out["a2_lad_neighbour_degree_mean"] = round(float(np.mean(deg)), 3)
out["a2_lad_isolated"] = int(sum(d == 0 for d in deg))
out["a2_nca_count"] = len(NCA.codes)

# gain-site NCA by point in polygon
site_nca, miss = {}, 0
for s in full:
    e = allocs.loc[allocs.ref == s["referenceNumber"], ["site_e", "site_n"]]
    if not len(e) or not np.isfinite(e.iloc[0, 0]):
        continue
    i = NCA.locate(float(e.iloc[0, 0]), float(e.iloc[0, 1]))
    if i < 0:
        miss += 1
    else:
        site_nca[s["referenceNumber"]] = NCA.codes[i]
print(f"    gain sites placed in an NCA: {len(site_nca)}, outside every NCA polygon: {miss}")
out["a2_sites_in_nca"] = len(site_nca)
out["a2_sites_outside_nca"] = int(miss)

# the NCA set of each district, sampled by its LSOA population-weighted centroids
lsoa = pd.read_parquet(PROC / "lsoa_imd.parquet")
pwc = json.load(open(RAW / "lsoa11_pwc_27700.json"))
xy = {f["attributes"]["lsoa11cd"]: (f["geometry"]["x"], f["geometry"]["y"])
      for f in pwc["features"] if f.get("geometry")}
lad_ncas = collections.defaultdict(set)
for r in lsoa.itertuples():
    p = xy.get(r.lsoa11cd)
    if not p:
        continue
    i = NCA.locate(*p)
    if i >= 0:
        lad_ncas[r.lad24cd].add(NCA.codes[i])
print(f"    districts with at least one NCA sampled: {len(lad_ncas)}; mean NCAs per "
      f"district {np.mean([len(v) for v in lad_ncas.values()]):.2f}")
out["a2_districts_with_nca"] = len(lad_ncas)
out["a2_mean_ncas_per_district"] = round(float(np.mean([len(v) for v in lad_ncas.values()])), 3)


def required_tier(orig_cd, dest_cd, dest_nca):
    """The rung the statute requires, given what the register lets us observe.
    The impact is located only to its planning authority, so the impact's NCA is
    taken as the SET of NCAs sampled inside that authority.  That set is
    generous, which makes tier 1 an upper bound and any recovered discount on a
    tier-1 pair the conservative direction."""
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


res["dest_nca"] = res.ref.map(site_nca)
res["tier_req"] = [required_tier(o, d, n) for o, d, n in
                   zip(res.orig_lad24cd, res.site_lad24cd, res.dest_nca)]
G = res[res.tier_req.notna()].copy()
print(f"\n    allocations with both a recovered and a required rung: {len(G)} "
      f"({G.area_units.sum():.1f} credited units)")

print("\nATTACK 2a  hard falsification: gain site inside the buyer's own district")
ins = G[G.orig_lad24cd == G.site_lad24cd]
share1 = float((ins.m == 1.0).mean())
share1u = float(ins.loc[ins.m == 1.0, "area_units"].sum() / ins.area_units.sum())
print(f"           n = {len(ins)} allocations, {ins.area_units.sum():.1f} units. "
      f"Statute forces m = 1.00.")
print(f"           recovered m = 1.00 for {share1:.4f} of allocations, "
      f"{share1u:.4f} of units.  Distribution: {ins.m.value_counts().to_dict()}")
out["a2a_n"] = len(ins)
out["a2a_units"] = round(float(ins.area_units.sum()), 3)
out["a2a_share_m1_allocations"] = round(share1, 4)
out["a2a_share_m1_units"] = round(share1u, 4)
out["a2a_distribution"] = {str(k): int(v) for k, v in ins.m.value_counts().items()}

print("\nATTACK 2b  three-tier concordance with the statutory rule")
ct = pd.crosstab(G.tier_req, G.m)
print(ct.to_string())
conc = float((G.tier_req == G.m).mean())
concu = float(G.loc[G.tier_req == G.m, "area_units"].sum() / G.area_units.sum())
rho = float(np.corrcoef(G.tier_req, G.m)[0, 1])
# chance agreement under independence, i.e. Cohen's kappa
pe = float(sum((G.tier_req == t).mean() * (G.m == t).mean() for t in STATUTORY))
kappa = (conc - pe) / (1 - pe)
print(f"           exact concordance {conc:.4f} of allocations, {concu:.4f} of units; "
      f"kappa {kappa:.4f}; correlation {rho:.4f}")
by = G.groupby("tier_req").agg(n=("m", "size"), mean_recovered_m=("m", "mean"),
                               units=("area_units", "sum"))
print(by.round(3).to_string())
out["a2b_concordance_allocations"] = round(conc, 4)
out["a2b_concordance_units"] = round(concu, 4)
out["a2b_kappa"] = round(kappa, 4)
out["a2b_correlation"] = round(rho, 4)
out["a2b_crosstab"] = {str(k): {str(kk): int(vv) for kk, vv in v.items()}
                       for k, v in ct.to_dict("index").items()}
out["a2b_mean_recovered_by_required"] = {str(k): round(float(v), 4)
                                         for k, v in by.mean_recovered_m.items()}

print("\nATTACK 2c  distance gradient (a spatial multiplier must fall with distance)")
V = res[res.dist_km.notna()].copy()
V["band"] = pd.cut(V.dist_km, [-1, 10, 25, 50, 100, 200, 1e9],
                   labels=["<10", "10-25", "25-50", "50-100", "100-200", "200+"])
bd = V.groupby("band", observed=True).apply(
    lambda d: pd.Series({"n": len(d), "units": d.area_units.sum(),
                         "H": wmean(d), "share_m1": float((d.m == 1).mean())}),
    include_groups=False)
print(bd.round(3).to_string())
sp_rho = float(pd.Series(V.dist_km).corr(pd.Series(V.m), method="spearman"))
print(f"           Spearman correlation of recovered m with distance: {sp_rho:.4f}")
out["a2c_by_distance"] = {str(k): {kk: round(float(vv), 4) for kk, vv in v.items()}
                          for k, v in bd.to_dict("index").items()}
out["a2c_spearman_m_distance"] = round(sp_rho, 4)

print("\nATTACK 2d  selection and bounds")
A2 = A.merge(allocs[["ref", "dev_ref", "dist_km", "body", "cross_lad",
                     "orig_lad24cd", "site_lad24cd"]]
             .drop_duplicates(["ref", "dev_ref"]), on=["ref", "dev_ref"], how="left")
A2["resolved"] = A2.m.notna()
pos = A2[A2.area_units > 0]
print("           resolution rate by credited-unit size decile:")
pos = pos.assign(dec=pd.qcut(pos.area_units, 10, labels=False, duplicates="drop"))
tab = pos.groupby("dec").agg(n=("resolved", "size"), rate=("resolved", "mean"),
                             med_units=("area_units", "median"))
print(tab.round(3).to_string())
out["a2d_resolution_by_size_decile"] = {int(k): {kk: round(float(vv), 4)
                                                 for kk, vv in v.items()}
                                        for k, v in tab.to_dict("index").items()}
rr_cross = pos.groupby(pos.cross_lad.astype("boolean")).resolved.mean()
print(f"           resolution rate, same district {rr_cross.get(False, np.nan):.4f} vs "
      f"crossing {rr_cross.get(True, np.nan):.4f}")
out["a2d_resolution_same_district"] = round(float(rr_cross.get(False, np.nan)), 4)
out["a2d_resolution_cross_district"] = round(float(rr_cross.get(True, np.nan)), 4)

inf = res[res.informative]
print(f"           H on informative parcels only: {wmean(inf):.4f} "
      f"(n {len(inf)}, {inf.area_units.sum():.1f} units) vs headline {H0:.4f}")
unres_u = float(A.loc[A.m.isna() & (A.area_units > 0), "area_units"].sum())
tot_u = float(A.loc[A.area_units > 0, "area_units"].sum())
lo_bound = (wmean(res) * res.area_units.sum() + 0.5 * unres_u) / (res.area_units.sum() + unres_u)
hi_bound = (wmean(res) * res.area_units.sum() + 1.0 * unres_u) / (res.area_units.sum() + unres_u)
mid_bound = (wmean(res) * res.area_units.sum() + wmean(res) * unres_u) / (res.area_units.sum() + unres_u)
print(f"           worst-case bounds over the {unres_u:.1f} unresolved units "
      f"({100*unres_u/tot_u:.1f} per cent of the register): "
      f"H in [{lo_bound:.4f}, {hi_bound:.4f}], missing-at-random {mid_bound:.4f}")
out["a2d_H_informative"] = round(wmean(inf), 4)
out["a2d_unresolved_units"] = round(unres_u, 3)
out["a2d_unresolved_share"] = round(unres_u / tot_u, 4)
out["a2d_bound_lo"] = round(lo_bound, 4)
out["a2d_bound_hi"] = round(hi_bound, 4)
out["a2d_bound_mar"] = round(mid_bound, 4)

# broker leave-one-out
lo1 = []
for b in res.groupby("body").area_units.sum().sort_values(ascending=False).head(10).index:
    d = res[res.body != b]
    lo1.append({"drop": b, "H": round(wmean(d), 4), "n": len(d)})
print("           leave-one-broker-out H range: "
      f"{min(x['H'] for x in lo1):.4f} to {max(x['H'] for x in lo1):.4f}")
out["a2d_leave_one_broker_out"] = lo1

print("\nATTACK 2e  is the recovered multiplier flat in allocation size?")
r2 = res[res.area_units > 0].copy()
r2["dec"] = pd.qcut(r2.area_units, 10, labels=False, duplicates="drop")
t2 = r2.groupby("dec").agg(n=("m", "size"), med_units=("area_units", "median"),
                           H=("m", "mean"))
print(t2.round(3).to_string())
sz_rho = float(pd.Series(np.log(r2.area_units)).corr(pd.Series(r2.m), method="spearman"))
print(f"           Spearman correlation of recovered m with log credited units: {sz_rho:.4f}")
out["a2e_H_by_size_decile"] = {int(k): {kk: round(float(vv), 4) for kk, vv in v.items()}
                               for k, v in t2.to_dict("index").items()}
out["a2e_spearman_m_size"] = round(sz_rho, 4)

print("\nATTACK 2f  is the unresolved half at the same distances as the resolved half?")
A2["req"] = [required_tier(o, d, site_nca.get(r))
             for o, d, r in zip(A2.orig_lad24cd, A2.site_lad24cd, A2.ref)]
dd = A2[A2.area_units > 0].groupby("resolved").agg(
    n=("dist_km", "size"), med_km=("dist_km", "median"),
    p75_km=("dist_km", lambda s: s.quantile(0.75)),
    mean_req=("req", "mean"), units=("area_units", "sum"))
print(dd.round(3).to_string())
out["a2f_by_resolution"] = {str(k): {kk: round(float(vv), 4) for kk, vv in v.items()}
                            for k, v in dd.to_dict("index").items()}

# geography imputation: give every unresolved allocation the mean recovered m of
# its own required statutory tier, then recompute H over the whole register
mmap = by.mean_recovered_m.to_dict()
imp = A2[A2.area_units > 0].copy()
imp["m_imp"] = np.where(imp.m.notna(), imp.m, imp.req.map(mmap))
imp = imp[imp.m_imp.notna()]
H_imp = float(np.sum(imp.area_units * imp.m_imp) / np.sum(imp.area_units))
P_imp = float(np.sum(imp.area_units / imp.m_imp) / np.sum(imp.area_units))
print(f"           geography-imputed H over {imp.area_units.sum():.1f} units "
      f"({100*imp.area_units.sum()/tot_u:.1f} per cent of the register): {H_imp:.4f}, "
      f"premium {P_imp:.4f}")
out["a2f_H_geography_imputed"] = round(H_imp, 4)
out["a2f_premium_geography_imputed"] = round(P_imp, 4)

CUTS = {
    "headline, directly recovered": (wmean(res), premium(res),
                                     float(res.area_units.sum())),
    "within-parcel identified only": (wmean(inf), premium(inf),
                                      float(inf.area_units.sum())),
    "geography-imputed, whole register": (H_imp, P_imp, float(imp.area_units.sum())),
}
print("\n           the range of cuts, least favourable last:")
for k, (h, p, u) in sorted(CUTS.items(), key=lambda kv: kv[1][0]):
    print(f"             {k:36s} H {h:.4f}  premium {p:.4f}  on {u:8.1f} units")
out["cuts"] = {k: {"H": round(v[0], 4), "premium": round(v[1], 4),
                   "units": round(v[2], 2)} for k, v in CUTS.items()}
out["least_favourable_cut"] = max(CUTS, key=lambda k: CUTS[k][0])
out["least_favourable_H"] = round(max(v[0] for v in CUTS.values()), 4)
out["least_favourable_premium"] = round(
    CUTS[max(CUTS, key=lambda k: CUTS[k][0])][1], 4)
out["a2f_imputed_units"] = round(float(imp.area_units.sum()), 3)
out["a2f_imputed_share"] = round(float(imp.area_units.sum() / tot_u), 4)

# --------------------------------------------------------------------------- #
a1 = ("SURVIVED" if p_perm < 0.05 and out["a1_profile_statutory_rank"] == 1 else "DAMAGED")
a2i = ("SURVIVED" if share1 >= 0.95 and kappa > 0.4 and sp_rho < -0.3 else "DAMAGED")
a2ii = ("SURVIVED" if abs(wmean(inf) - H0) < 0.02 and out["a2d_unresolved_share"] < 0.25
        else "WEAKENED")
verdicts = [
    f"attack 1, the ladder is an artefact of a flexible fit: {a1}",
    f"attack 2 part one, the recovered quantity is not the spatial multiplier: {a2i}",
    f"attack 2 part two, the resolved sample is selected: {a2ii}",
]
overall = "OVERTURNED" if "DAMAGED" in (a1, a2i) else (
    "WEAKENED" if a2ii == "WEAKENED" else "SURVIVES")
verdicts.append(f"combined outcome for the headline: {overall}")
out["verdicts"] = verdicts
out["attack_outcome"] = overall
print("\n" + "\n".join(verdicts))

res.to_parquet(PROC / "geo_tiers.parquet", index=False)
out["runtime_s"] = round(time.time() - t0, 1)
(RES / "ladder_attack.json").write_text(json.dumps(out, indent=1, default=str))
print(f"\nwrote results/ladder_attack.json  ({out['runtime_s']} s)")
