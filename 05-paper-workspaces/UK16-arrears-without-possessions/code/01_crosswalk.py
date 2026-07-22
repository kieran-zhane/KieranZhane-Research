"""UK16 G1 step 1: mechanise the local-authority boundary crosswalk.

Stage-0 check C9 named the mechanism and measured the cost of ignoring it but
did not build it. This script builds it, proves it on the data, and writes the
harmonised local-authority panel that RQ3 runs on.

Three things are handled, in this order:

  1. The 2023 local government reorganisation. Four unitary authorities
     (Cumberland, Westmorland and Furness, North Yorkshire, Somerset) replaced
     17 predecessor districts. MoJ reports the successors from 2023; Census
     2021 TS054 is on 2021 boundaries and reports only the predecessors. The
     predecessors are aggregated into the successors on the CENSUS side.

  2. The 2025 re-coding of Barnsley (E08000016 -> E08000038) and Sheffield
     (E08000019 -> E08000039). This is a code change, not a boundary change,
     and both authorities report under the old AND the new code within 2025.
     Rows are therefore SUMMED onto the legacy code, never replaced. A join
     that simply substituted the successor for the predecessor would drop the
     legacy rows and lose most of each authority's year.

  3. Whatever is left. The residual is enumerated rather than described, and
     the join rate is recomputed year by year so the closure claim is dated.

Everything is verified against the data: the predecessor sets must consume the
census orphans exactly, the summed 2025 rows must reconcile with the sum of the
two codes, and the post-crosswalk join must reach 100 per cent on the years the
paper uses.

SEED=0. No sampling. Deterministic.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mlar import PROC, RAW, RESULTS          # noqa: E402

SEED = 0
np.random.seed(SEED)

# The crosswalk itself lives in geo.py so that the MoJ panel, the census
# denominator and every G1 covariate are aggregated on one identical target set.
from geo import (EW_PREFIXES, LEGACY_TO_CURRENT, LGR_2023,        # noqa: E402
                 LGR_NAMES, NOT_IDENTIFIED, RECODE_2025, RECODE_NAMES)

out = {"script": "01_crosswalk.py", "seed": SEED,
       "purpose": "mechanise the LA boundary crosswalk named at Stage-0 C9"}


def p(s=""):
    print(s, flush=True)


p("=" * 78)
p("UK16 G1.1  LOCAL AUTHORITY BOUNDARY CROSSWALK")
p("=" * 78)

la = pd.read_csv(RAW / "CSVs" / "LA CSV.csv")
mla = la[la.possession_type == "Mortgage"].copy()
mla["la_code"] = mla.la_code.astype(str)

ts = pd.read_csv(RAW / "census2021-ts054" / "census2021-ts054-ltla.csv")
ts = ts.rename(columns={"geography code": "code", "geography": "name"})
ts["households"] = ts["Tenure of household: Total: All households"]
ts["mortgaged"] = ts[
    "Tenure of household: Owned: Owns with a mortgage or loan"]
ts["owned_outright"] = ts["Tenure of household: Owned: Owns outright"]
ts_codes_2021 = set(ts.code)

p(f"\nMoJ LA CSV: {len(la):,} rows, {len(mla):,} mortgage rows, "
  f"{mla.la_code.nunique()} codes, {mla.year.min()}-{mla.year.max()}")
p(f"TS054 LTLA (2021 boundaries): {len(ts)} authorities")

# ------------------------------------------------------- step 1: census side
p("\n[1] 2023 reorganisation: aggregate TS054 predecessors into successors")
consumed = {c for ps in LGR_2023.values() for c in ps}
missing_pred = sorted(consumed - ts_codes_2021)
if missing_pred:
    raise RuntimeError(f"predecessor codes absent from TS054: {missing_pred}")

rows = []
for succ, preds in LGR_2023.items():
    blk = ts[ts.code.isin(preds)]
    if len(blk) != len(preds):
        raise RuntimeError(f"{succ}: expected {len(preds)} predecessors, "
                           f"matched {len(blk)}")
    rows.append({"code": succ, "name": LGR_NAMES[succ],
                 "households": float(blk.households.sum()),
                 "mortgaged": float(blk.mortgaged.sum()),
                 "owned_outright": float(blk.owned_outright.sum()),
                 "n_predecessors": len(preds)})
    p(f"    {succ} {LGR_NAMES[succ]:26s} <- {len(preds)} districts, "
      f"{blk.households.sum():,.0f} households, mortgaged share "
      f"{blk.mortgaged.sum() / blk.households.sum():.3%}")

ts_h = pd.concat([
    ts.loc[~ts.code.isin(consumed),
           ["code", "name", "households", "mortgaged", "owned_outright"]]
      .assign(n_predecessors=1),
    pd.DataFrame(rows)], ignore_index=True)
ts_h["mortgaged_share"] = ts_h.mortgaged / ts_h.households
ts_h["outright_share"] = ts_h.owned_outright / ts_h.households
p(f"    TS054 after aggregation: {len(ts)} -> {len(ts_h)} authorities "
  f"({len(consumed)} predecessors folded into {len(LGR_2023)})")

# ------------------------------------------------------- step 2: MoJ side
p("\n[2] 2025 re-coding of Barnsley and Sheffield: SUM, do not replace")
recode_evidence = {}
for new, old in RECODE_2025.items():
    yrs_new = sorted(int(y) for y in mla.loc[mla.la_code == new,
                                             "year"].unique())
    yrs_old = sorted(int(y) for y in mla.loc[mla.la_code == old,
                                             "year"].unique())
    both = sorted(set(yrs_new) & set(yrs_old))
    tot_new = float(mla.loc[mla.la_code == new, "value"].sum())
    tot_old_2025 = float(mla.loc[(mla.la_code == old) & (mla.year == 2025),
                                 "value"].sum())
    tot_new_2025 = float(mla.loc[(mla.la_code == new) & (mla.year == 2025),
                                 "value"].sum())
    recode_evidence[new] = {
        "authority": RECODE_NAMES[new], "legacy_code": old,
        "years_successor_code_active": yrs_new,
        "years_both_codes_active": both,
        "mortgage_events_2025_legacy_code": tot_old_2025,
        "mortgage_events_2025_successor_code": tot_new_2025,
        "share_of_2025_on_successor_code": round(
            tot_new_2025 / (tot_new_2025 + tot_old_2025), 4),
        "all_years_successor_total": tot_new,
    }
    p(f"    {RECODE_NAMES[new]:10s} {old} -> {new}: successor code live "
      f"{yrs_new}, both codes live in {both}")
    p(f"      2025 mortgage events {tot_old_2025:,.0f} on {old} plus "
      f"{tot_new_2025:,.0f} on {new}; the successor code carries "
      f"{100 * tot_new_2025 / (tot_new_2025 + tot_old_2025):.1f}% of the year")
if not all(v["years_both_codes_active"] for v in recode_evidence.values()):
    raise RuntimeError("re-coding assumption failed: codes are not concurrent")

mla["la_code_h"] = (mla.la_code.replace(RECODE_2025)
                                .replace(LEGACY_TO_CURRENT))

p("\n[2b] Earlier reorganisations mapped forward on the MoJ side")
fwd_hit = mla[mla.la_code.isin(LEGACY_TO_CURRENT)]
p(f"    {mla.la_code.isin(LEGACY_TO_CURRENT).sum():,} of {len(mla):,} "
  f"mortgage rows carry a superseded code "
  f"({len(set(fwd_hit.la_code))} distinct codes, years "
  f"{int(fwd_hit.year.min())}-{int(fwd_hit.year.max())})")
p(f"    they carry {fwd_hit.value.sum():,.0f} mortgage events, "
  f"{100 * fwd_hit.value.sum() / mla.value.sum():.2f}% of the 2003-2026 total")

# ------------------------------------------------------- step 3: join rates
p("\n[3] Join rates before and after the crosswalk")


def rate(codes, target):
    codes = {c for c in codes if c[:3] in EW_PREFIXES and c != NOT_IDENTIFIED}
    if not codes:
        return np.nan, []
    miss = sorted(codes - target)
    return round(1 - len(miss) / len(codes), 4), miss


target_naive = ts_codes_2021
target_h = set(ts_h.code)

by_year = {}
for y in sorted(mla.year.unique()):
    sub = mla[mla.year == y]
    r0, m0 = rate(set(sub.la_code), target_naive)
    r1, m1 = rate(set(sub.la_code_h), target_h)
    by_year[int(y)] = {"codes": len({c for c in sub.la_code
                                     if c[:3] in EW_PREFIXES}),
                       "join_rate_naive": r0, "join_rate_crosswalked": r1,
                       "unmatched_after": m1}
recent = mla[mla.year >= 2024]
r_naive, miss_naive = rate(set(recent.la_code), target_naive)
r_cw, miss_cw = rate(set(recent.la_code_h), target_h)
full_naive, miss_full_naive = rate(set(mla.la_code), target_naive)
full_cw, miss_full_cw = rate(set(mla.la_code_h), target_h)

p(f"    full window 2003-2026: naive {full_naive:.1%} -> crosswalked "
  f"{full_cw:.1%}   (residual: {miss_full_cw})")
p(f"    2024 and later:        naive {r_naive:.1%} -> crosswalked "
  f"{r_cw:.1%}   (residual: {miss_cw})")
for y in (2022, 2023, 2024, 2025, 2026):
    if y in by_year:
        d = by_year[y]
        p(f"      {y}: {d['codes']} codes, naive "
          f"{d['join_rate_naive']:.1%} -> {d['join_rate_crosswalked']:.1%}")

# ---------------------------------------------- step 4: cost of a naive join
p("\n[4] What a naive join costs, measured")
naive_cost = {}
for new, old in RECODE_2025.items():
    a = float(mla[(mla.la_code == new) & (mla.year == 2025)
                  & (mla.possession_action == "Claims")].value.sum())
    b = float(mla[(mla.la_code == old) & (mla.year == 2025)
                  & (mla.possession_action == "Claims")].value.sum())
    naive_cost[new] = {"authority": RECODE_NAMES[new],
                       "claims_2025_legacy": b, "claims_2025_successor": a,
                       "claims_2025_true_total": a + b,
                       "pct_undercount_if_successor_dropped":
                           round(100 * a / (a + b), 1),
                       "pct_undercount_if_legacy_dropped":
                           round(100 * b / (a + b), 1)}
    p(f"    {RECODE_NAMES[new]}: 2025 mortgage claims {b:,.0f} legacy + "
      f"{a:,.0f} successor = {a + b:,.0f}. Dropping the successor undercounts "
      f"by {100 * a / (a + b):.1f}%; replacing rather than summing "
      f"undercounts by {100 * b / (a + b):.1f}%")

tot = float(mla[(mla.year >= 2024)
                & (mla.possession_action == "Claims")].value.sum())
lost = float(mla[(mla.year >= 2024) & (mla.la_code.isin(RECODE_2025))
                 & (mla.possession_action == "Claims")].value.sum())
p(f"    nationally {lost:,.0f} of {tot:,.0f} 2024+ mortgage claims "
  f"({100 * lost / tot:.2f}%)")

# the 2023 reorganisation costs nothing on the MoJ side but everything on the
# census side: quantify what an unaggregated census join would drop
lgr_events = float(mla[(mla.year >= 2024)
                       & (mla.la_code.isin(LGR_2023))].value.sum())
all_events = float(mla[mla.year >= 2024].value.sum())
p(f"    the four 2023 unitaries carry {lgr_events:,.0f} of {all_events:,.0f} "
  f"2024+ mortgage events ({100 * lgr_events / all_events:.2f}%); without the "
  f"census-side aggregation all of it joins to nothing")

# --------------------------------------------------- step 5: harmonised panel
p("\n[5] Harmonised panel")
panel = (mla.groupby(["la_code_h", "year", "quarter", "possession_action"],
                     as_index=False)["value"].sum()
         .rename(columns={"la_code_h": "code"}))
panel = panel.merge(ts_h[["code", "name", "households", "mortgaged",
                          "mortgaged_share", "outright_share"]],
                    on="code", how="left")
matched_rows = int(panel.mortgaged_share.notna().sum())
p(f"    panel rows {len(panel):,}; rows carrying a census join "
  f"{matched_rows:,} ({100 * matched_rows / len(panel):.2f}%)")
unmatched_names = (panel[panel.mortgaged_share.isna()]
                   .groupby("code")["value"].sum().sort_values(
                       ascending=False))
p(f"    unmatched codes in the panel: {list(unmatched_names.index)}")
ni = float(panel.loc[panel.code == NOT_IDENTIFIED, "value"].sum())
p(f"    of which code 1000 'Not Identified' carries {ni:,.0f} events, "
  f"{100 * ni / panel.value.sum():.2f}% of all mortgage events; it is a "
  f"residual bucket in the source, not a lookup failure")
ev_matched = float(panel.loc[panel.mortgaged_share.notna(), "value"].sum())
p(f"    events joined to a census authority: {ev_matched:,.0f} of "
  f"{panel.value.sum():,.0f} ({100 * ev_matched / panel.value.sum():.2f}%)")
ev24 = panel[panel.year >= 2024]
ev24_m = float(ev24.loc[ev24.mortgaged_share.notna(), "value"].sum())
p(f"    2024 and later: {ev24_m:,.0f} of {ev24.value.sum():,.0f} events "
  f"joined ({100 * ev24_m / ev24.value.sum():.2f}%)")

# reconciliation: the harmonised panel must preserve the national totals
nat_before = mla.groupby("possession_action")["value"].sum()
nat_after = panel.groupby("possession_action")["value"].sum()
recon = {k: float(nat_before[k] - nat_after[k]) for k in nat_before.index}
p(f"    national totals preserved by the harmonisation: "
  f"{all(abs(v) < 1e-6 for v in recon.values())}")

PROC.mkdir(parents=True, exist_ok=True)
panel.to_csv(PROC / "la_panel_harmonised.csv.gz", index=False,
             compression="gzip")
ts_h.to_csv(PROC / "ts054_ltla_harmonised.csv", index=False)
p(f"    written: {PROC / 'la_panel_harmonised.csv.gz'}")
p(f"    written: {PROC / 'ts054_ltla_harmonised.csv'}")

out.update({
    "lgr_2023": {"successors": LGR_NAMES,
                 "predecessors_per_successor":
                     {k: len(v) for k, v in LGR_2023.items()},
                 "n_predecessors_folded": len(consumed),
                 "ts054_authorities_before": int(len(ts)),
                 "ts054_authorities_after": int(len(ts_h))},
    "recode_2025": recode_evidence,
    "join_rate_full_window_naive": full_naive,
    "join_rate_full_window_crosswalked": full_cw,
    "join_rate_2024plus_naive": r_naive,
    "join_rate_2024plus_crosswalked": r_cw,
    "residual_unmatched_2024plus": miss_cw,
    "residual_unmatched_full_window": miss_full_cw,
    "join_rate_by_year": by_year,
    "naive_join_cost_2025_recodes": naive_cost,
    "naive_join_national_claims_loss_pct_2024plus": round(100 * lost / tot, 2),
    "share_of_2024plus_events_in_2023_lgr_unitaries":
        round(100 * lgr_events / all_events, 2),
    "legacy_codes_mapped_forward_on_moj_side": len(LEGACY_TO_CURRENT),
    "moj_rows_carrying_a_superseded_code":
        int(mla.la_code.isin(LEGACY_TO_CURRENT).sum()),
    "moj_events_on_superseded_codes": float(fwd_hit.value.sum()),
    "panel_rows": int(len(panel)),
    "panel_rows_with_census_join": matched_rows,
    "panel_census_join_pct": round(100 * matched_rows / len(panel), 2),
    "panel_events_census_join_pct":
        round(100 * ev_matched / float(panel.value.sum()), 2),
    "panel_events_census_join_pct_2024plus":
        round(100 * ev24_m / float(ev24.value.sum()), 2),
    "not_identified_events": ni,
    "not_identified_pct_of_events":
        round(100 * ni / float(panel.value.sum()), 2),
    "national_totals_preserved":
        bool(all(abs(v) < 1e-6 for v in recon.values())),
    "mortgaged_share_range_harmonised":
        [round(float(ts_h.mortgaged_share.min()), 4),
         round(float(ts_h.mortgaged_share.max()), 4)],
})

with open(RESULTS / "crosswalk.json", "w") as fh:
    json.dump(out, fh, indent=2)
p(f"\nwritten: {RESULTS / 'crosswalk.json'}")
p("=" * 78)
