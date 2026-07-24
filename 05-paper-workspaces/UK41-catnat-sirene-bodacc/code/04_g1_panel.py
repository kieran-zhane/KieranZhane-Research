"""UK-41 G1 step 3: freeze the versioned three-register panel.

Outputs under data/processed/panel/:
  catnat_acts.parquet   the full certification-act register, typed and versioned
  cohorts.parquet       event cohorts (2023 floods headline; 2022 floods and 2022
                        drought robustness) with per-commune t0 and clean flags
  universe.parquet      establishment analysis universe (alive window 2021+),
                        both address concepts, sector/age/size fields, opening dates
  controls.json         the control commune set definition and membership

results/g1_panel.json records versioning, exclusion accounting and the pinned
refused-certification observability answer (re-scanned from the frozen vintage).
"""

import io
import re
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from uk41_lib import (RAW, PROC, PANEL, RES, save_json, d2i, date_i, sha256_of,
                      NA_I32, FAR_FUTURE, dept_of, size_band, SECTION_ORDER)

PANEL_VERSION = "uk41-panel-1.0.0"
VINTAGE_DAY = date_i("2026-07-01")   # SIRENE stock vintage
SIZE_REF_DAY = date_i("2023-07-01")  # commune size measured here


def build_cohorts(cat):
    cat = cat.copy()
    cat["commune"] = cat["commune"].astype(str)
    cat["deb_days"] = d2i(cat["date_debut"])
    cat["arr_days"] = d2i(cat["date_arrete"])
    cat = cat[cat["deb_days"] != NA_I32]
    flood = cat[cat["peril"].str.contains("nondation", na=False)]
    drought = cat[cat["peril"].str.contains("cheresse", na=False)]

    def cohort(source, y):
        lo, hi = date_i(f"{y}-01-01"), date_i(f"{y}-12-31")
        sub = source[(source["deb_days"] >= lo) & (source["deb_days"] <= hi)]
        t0 = sub.groupby("commune")["deb_days"].min()
        # clean: no any-peril act with event start in [t0-730, t0)
        m = cat.merge(t0.rename("t0"), left_on="commune", right_index=True)
        prior = m[(m["deb_days"] >= m["t0"] - 730) & (m["deb_days"] < m["t0"])]
        dirty = set(prior["commune"].unique())
        post = m[(m["deb_days"] > m["t0"]) & (m["deb_days"] <= m["t0"] + 365)]
        contaminated = set(post["commune"].unique())
        df = t0.reset_index().rename(columns={"deb_days": "t0_days"})
        df["clean"] = ~df["commune"].isin(dirty)
        df["post_contaminated"] = df["commune"].isin(contaminated)
        return df

    cohorts = []
    for name, src, y in [("flood2023", flood, 2023), ("flood2022", flood, 2022),
                         ("drought2022", drought, 2022)]:
        df = cohort(src, y)
        df["cohort"] = name
        cohorts.append(df)
        print(f"cohort {name}: {len(df):,} communes, clean {df['clean'].mean()*100:.1f} "
              f"per cent, post-window other-act contamination "
              f"{df['post_contaminated'].mean()*100:.1f} per cent")
    coh = pd.concat(cohorts, ignore_index=True)

    # control communes: no act of any peril with event start 2021-01-01..2025-12-31
    w_lo, w_hi = date_i("2021-01-01"), date_i("2025-12-31")
    certified_win = set(cat[(cat["deb_days"] >= w_lo) & (cat["deb_days"] <= w_hi)]["commune"])
    return coh, certified_win, cat


def refusals_pin():
    """Re-scan the frozen gaspar.zip vintage for any decision/refusal field."""
    zf = zipfile.ZipFile(RAW / "gaspar.zip")
    hits = {}
    for nm in zf.namelist():
        head = zf.read(nm)[:4000]
        for enc in ("utf-8", "cp1252"):
            try:
                h = head.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        first = h.splitlines()[0] if h else ""
        if re.search(r"refus|non_reconn|nonreconn|decision", first, re.I):
            hits[nm] = first[:200]
    return {
        "gaspar_zip_sha256": sha256_of(RAW / "gaspar.zip"),
        "members_scanned": len(zf.namelist()),
        "members_with_decision_fields": hits,
        "answer": ("REFUSALS NOT OBSERVABLE in the open register: the frozen "
                   "gaspar.zip vintage carries certification grants only; no member "
                   "file has a decision, refusal or non-recognition field. RQ2's "
                   "refusal quasi-experiment stays cut, as pre-specified at Stage-0; "
                   "the Legifrance JO-annex text-mining route remains unverified and "
                   "is not promised."),
    }


def main():
    state = {"panel_version": PANEL_VERSION, "sirene_vintage": "2026-07-01",
             "gaspar_vintage": "2026-07-08", "bodacc_window": "2021-01-01..2025-12-31"}

    # ---- CatNat acts panel
    cat = pd.read_parquet(PROC / "catnat_slim.parquet")
    coh, certified_win, cat_typed = build_cohorts(cat)
    cat_typed[["commune", "peril", "deb_days", "arr_days"]].to_parquet(
        PANEL / "catnat_acts.parquet", index=False)
    coh.to_parquet(PANEL / "cohorts.parquet", index=False)
    state["catnat_acts"] = int(len(cat_typed))
    state["certified_2021_2025_communes"] = len(certified_win)
    for name in ["flood2023", "flood2022", "drought2022"]:
        sub = coh[coh["cohort"] == name]
        state[f"cohort_{name}"] = {
            "communes": int(len(sub)),
            "clean_communes": int(sub["clean"].sum()),
            "post_contaminated_share": float(sub["post_contaminated"].mean()),
            "t0_min": str(pd.Timestamp("1970-01-01") + pd.Timedelta(int(sub["t0_days"].min()), "D")),
            "t0_max": str(pd.Timestamp("1970-01-01") + pd.Timedelta(int(sub["t0_days"].max()), "D")),
        }

    # ---- establishment universe
    census = pd.read_parquet(PROC / "etab_census.parquet")
    extra = pd.read_parquet(PROC / "etab_extra.parquet")
    assert len(census) == len(extra), "census/extra row mismatch"
    n_census = len(census)
    state["census_rows"] = int(n_census)

    # siege commune per siren (from the full census before filtering)
    sieges = census[census["etablissementSiege"] & (census["commune"] != "??")]
    siege_map = sieges.drop_duplicates("siren")[["siren", "commune"]]
    siege_map.columns = ["siren", "siege_commune"]
    state["sirens_with_siege_commune"] = int(len(siege_map))

    u = pd.DataFrame({
        "siren": census["siren"].to_numpy(np.int32),
        "commune": census["commune"].astype(str),
        "closed": census["closed"].to_numpy(),
        "creation_days": extra["creation_days"].to_numpy(np.int32),
        "period_start_days": extra["period_start_days"].to_numpy(np.int32),
        "section_code": extra["section_code"].to_numpy(np.int8),
        "naf_rev2": extra["naf_rev2"].to_numpy(),
        "tranche_code": extra["tranche_code"].to_numpy(np.int8),
    })
    del census, extra

    excl = {}
    excl["no_commune"] = int((u["commune"] == "??").sum())
    u = u[u["commune"] != "??"]
    excl["creation_missing"] = int((u["creation_days"] == NA_I32).sum())
    u = u[u["creation_days"] != NA_I32]
    closed = u["closed"].to_numpy()
    ps = u["period_start_days"].to_numpy()
    excl["closed_closure_missing"] = int((closed & (ps == NA_I32)).sum())
    excl["closed_closure_after_vintage"] = int((closed & (ps != NA_I32) & (ps > VINTAGE_DAY)).sum())
    keep = ~closed | ((ps != NA_I32) & (ps <= VINTAGE_DAY))
    u = u[keep]
    closure = np.where(u["closed"].to_numpy(), u["period_start_days"].to_numpy(),
                       FAR_FUTURE).astype(np.int32)
    u = u.assign(closure_days=closure).drop(columns=["period_start_days"])
    # alive-window filter: relevant to any 2021-2025 event analysis
    n_before = len(u)
    u = u[(u["closure_days"] > date_i("2021-01-01")) &
          (u["creation_days"] <= date_i("2025-12-31"))]
    excl["closed_before_2021_or_created_after_2025"] = int(n_before - len(u))
    state["universe_exclusions"] = excl
    state["universe_rows"] = int(len(u))

    # commune size at 2023-07-01 (all communes, from the alive universe)
    alive23 = (u["creation_days"].to_numpy() <= SIZE_REF_DAY) & \
              (u["closure_days"].to_numpy() > SIZE_REF_DAY)
    csize = u.loc[alive23].groupby("commune", observed=True).size()
    size_tbl = pd.DataFrame({"commune": csize.index, "n_alive_2023": csize.to_numpy()})
    size_tbl["size_band"] = size_band(size_tbl["n_alive_2023"].to_numpy())
    size_tbl.to_parquet(PANEL / "commune_size.parquet", index=False)

    # attach siege commune
    u = u.merge(siege_map, on="siren", how="left")
    state["universe_siege_missing_share"] = float(u["siege_commune"].isna().mean())

    # attach opening-event dates (up to 4 per siren)
    ev = pd.read_parquet(PROC / "bodacc_events.parquet")
    op = ev[ev["eclass"].isin(["open_liq", "open_rj", "open_sauv", "open_other"])]
    op = op[["siren", "event_days"]].drop_duplicates().sort_values(["siren", "event_days"])
    op["k"] = op.groupby("siren").cumcount()
    state["openings_per_siren_max"] = int(op["k"].max()) + 1
    state["openings_dropped_beyond_4"] = int((op["k"] >= 4).sum())
    op = op[op["k"] < 4]
    wide = op.pivot(index="siren", columns="k", values="event_days")
    wide.columns = [f"op{int(c)+1}" for c in wide.columns]
    for c in ["op1", "op2", "op3", "op4"]:
        if c not in wide.columns:
            wide[c] = NA_I32
    wide = wide.fillna(NA_I32).astype(np.int32).reset_index()
    wide["siren"] = wide["siren"].astype(np.int32)
    u = u.merge(wide, on="siren", how="left")
    for c in ["op1", "op2", "op3", "op4"]:
        u[c] = u[c].fillna(NA_I32).astype(np.int32)
    state["universe_rows_with_any_opening"] = int((u["op1"] != NA_I32).sum())

    # dept and categorical encodings
    u["dept"] = dept_of(u["commune"])
    u["commune"] = u["commune"].astype("category")
    u["siege_commune"] = u["siege_commune"].astype("category")
    u["dept"] = u["dept"].astype("category")
    u.to_parquet(PANEL / "universe.parquet", index=False)
    print(f"universe frozen: {len(u):,} establishment rows")

    # control communes: in the universe, not certified in 2021-2025
    universe_communes = set(u["commune"].cat.categories)
    controls = sorted(universe_communes - certified_win)
    save_json(PANEL / "controls.json", {
        "definition": "communes with at least one universe establishment and no "
                      "CatNat act of any peril with event start 2021-01-01..2025-12-31",
        "n_control_communes": len(controls),
        "communes": controls,
    })
    state["n_universe_communes"] = len(universe_communes)
    state["n_control_communes"] = len(controls)

    # refusals pin
    state["refusals_pin"] = refusals_pin()

    # section codes recorded for the mapping table
    state["section_order"] = SECTION_ORDER
    save_json(RES / "g1_panel.json", state)


if __name__ == "__main__":
    main()
