"""UK-41 adversarial protocol v2: shared machinery for attacks A1 to A6.

Loads the frozen panel into flat numpy arrays, reproduces the registered S3
estimand exactly, and exposes the commune-cluster bootstrap used by every
attack. SEED=0, deterministic. No new downloads.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
from uk41_lib import (PANEL, PROC, RAW, RES, SEED, NA_I32, FAR_FUTURE,  # noqa: E402
                      SECTION_ORDER, AGE_EDGES, SIZE_EDGES, date_i, win_days,
                      point_estimate, aggregate_cells, bootstrap_stats, save_json)

V2OUT = Path(__file__).resolve().parents[2] / "results" / "v2"
V2OUT.mkdir(parents=True, exist_ok=True)

REPS = 400
N_SECTION = 22
N_SIZE = 4
N_AGE = 4


# ------------------------------------------------------------------ loading

def _dict_col(tab, name):
    """Dictionary column -> (int32 codes with -1 for null, list of categories)."""
    col = tab.column(name)
    if isinstance(col, pa.ChunkedArray):
        col = col.unify_dictionaries().combine_chunks()
    if isinstance(col, pa.ChunkedArray):
        col = col.chunk(0)
    cats = col.dictionary.to_pylist()
    idx = col.indices
    codes = np.asarray(idx.to_numpy(zero_copy_only=False))
    if idx.null_count:
        codes = np.where(np.isnan(codes.astype(float)), -1, codes)
    return codes.astype(np.int32), cats


class Panel:
    """Frozen establishment universe as flat arrays plus the commune vocabulary."""

    def __init__(self, extra_rows=None):
        cols = ["commune", "creation_days", "section_code", "closure_days",
                "siege_commune", "op1", "op2", "op3", "op4"]
        tab = pq.read_table(PANEL / "universe.parquet", columns=cols)
        comm_codes, comm_cats = _dict_col(tab, "commune")
        sieg_codes, sieg_cats = _dict_col(tab, "siege_commune")
        self.creation = tab.column("creation_days").to_numpy().astype(np.int32)
        self.closure = tab.column("closure_days").to_numpy().astype(np.int32)
        self.section = tab.column("section_code").to_numpy().astype(np.int8)
        self.op = np.stack([tab.column(f"op{k}").to_numpy().astype(np.int32)
                            for k in (1, 2, 3, 4)], axis=1)
        del tab

        size_tab = pq.read_table(PANEL / "commune_size.parquet")
        size_comm = size_tab.column("commune").to_pylist()
        size_band = np.asarray(size_tab.column("size_band").to_pylist(), dtype=np.int8)
        controls = json.loads((PANEL / "controls.json").read_text())["communes"]

        vocab = sorted(set(comm_cats) | set(sieg_cats) | set(map(str, controls))
                       | set(size_comm))
        self.vocab = vocab
        self.vidx = {c: i for i, c in enumerate(vocab)}
        self.NV = len(vocab)  # sentinel code == NV for missing

        def remap(codes, cats):
            lut = np.full(len(cats) + 1, self.NV, np.int32)
            for i, c in enumerate(cats):
                lut[i] = self.vidx[c]
            out = lut[np.where(codes >= 0, codes, len(cats))]
            return out.astype(np.int32)

        self.commune = remap(comm_codes, comm_cats)
        self.siege = remap(sieg_codes, sieg_cats)
        del comm_codes, sieg_codes

        self.size_lut = np.zeros(self.NV + 1, np.int8)
        for c, b in zip(size_comm, size_band):
            self.size_lut[self.vidx[c]] = b

        self.n_frozen = len(self.commune)
        self.age_extra = 0  # extra "age unknown" level, set by the permissive build
        if extra_rows is not None:
            self._append(extra_rows)

    def _append(self, r):
        """Append reinstated rows (A1 permissive universe). r: dict of arrays."""
        self.commune = np.concatenate([self.commune, r["commune"]])
        self.siege = np.concatenate([self.siege, r["siege"]])
        self.creation = np.concatenate([self.creation, r["creation"]])
        self.closure = np.concatenate([self.closure, r["closure"]])
        self.section = np.concatenate([self.section, r["section"]])
        self.op = np.concatenate([self.op, r["op"]], axis=0)

    # ---------------------------------------------------------- row features
    def alive(self, start):
        return (self.creation <= start) & (self.closure > start)

    def y_open(self, start, end):
        y = np.zeros(len(self.commune), dtype=bool)
        for k in range(4):
            o = self.op[:, k]
            y |= (o >= start) & (o <= end)
        return y

    def y_closure(self, start, end):
        return (self.closure >= start) & (self.closure <= end)

    def age(self, start, n_age=N_AGE):
        a = np.int64(start) - self.creation.astype(np.int64)
        band = np.searchsorted(AGE_EDGES[1:-1], a, side="right").astype(np.int8)
        if n_age > N_AGE:  # permissive universe: missing creation -> unknown band
            band = np.where(self.creation == NA_I32, np.int8(N_AGE), band).astype(np.int8)
        return band

    def size_of(self, codes):
        return self.size_lut[codes]


# ------------------------------------------------------------- estimand core

def lut_of(vidx, communes, NV):
    """Commune set -> (int32 lut over the vocabulary, n_communes)."""
    lut = np.full(NV + 1, -1, np.int32)
    for i, c in enumerate(sorted(map(str, communes))):
        j = vidx.get(c)
        if j is not None:
            lut[j] = i
    return lut, len(set(map(str, communes)))


def cells(section, age, size, n_age=N_AGE):
    code = (section.astype(np.int64) * n_age + age.astype(np.int64)) * N_SIZE \
        + size.astype(np.int64)
    return code.astype(np.int32), int(N_SECTION * n_age * N_SIZE)


def arm(p, expo_codes, lut, n_communes, alive, y, age, n_age):
    """Aggregate one arm (exposed or control) for a given exposure column."""
    ci = lut[expo_codes]
    m = alive & (ci >= 0)
    size = p.size_of(expo_codes[m])
    cell, ncell = cells(p.section[m], age[m], size, n_age)
    return aggregate_cells(ci[m].astype(np.int32), cell, y[m].astype(np.float64),
                           ncell, n_communes)


def estimand(p, expo_codes, exp_lut, n_exp, ctl_lut, n_ctl, alive, y, age,
             n_age=N_AGE):
    a1 = arm(p, expo_codes, exp_lut, n_exp, alive, y, age, n_age)
    a0 = arm(p, expo_codes, ctl_lut, n_ctl, alive, y, age, n_age)
    return a1, a0


def excess(a1, a0):
    return point_estimate(a1, a0)["excess_per_1000"]


def boot(pairs, n_exp, n_ctl, stat, reps=REPS, seed=SEED):
    """Commune-cluster bootstrap; identical resample applied to every pair."""
    lo, hi, se, arr = bootstrap_stats(pairs, n_exp, n_ctl, reps=reps, seed=seed,
                                      stat=stat)
    return lo, hi, se, arr


def pct_ci(v):
    return [float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))]


def cohort_communes(name, clean_only=True):
    tab = pq.read_table(PANEL / "cohorts.parquet").to_pydict()
    out = set()
    for c, cl, coh in zip(tab["commune"], tab["clean"], tab["cohort"]):
        if coh == name and (cl or not clean_only):
            out.add(str(c))
    return out


def control_communes():
    return set(map(str, json.loads((PANEL / "controls.json").read_text())["communes"]))


def verdict_line(name, stat_txt, threshold_txt, verdict):
    return f"{name}: {stat_txt} vs {threshold_txt} -> {verdict}"
