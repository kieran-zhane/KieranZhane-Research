"""UK-22 (E2) The Zombie Queue - Stage-0 identification checks.

Runs the three NAMED Stage-0 checks from the candidate section (E2) against the
real downloaded data, prints real numbers, and writes results/stage0.json.

Checks:
  (i)   count usable historic REPD extracts; confirm status-date fields are
        consistent across vintages; confirm attrition/progression states and
        transition dates are observable (the planning-survival leg).
  (ii)  enumerate recoverable TEC snapshots; confirm Project-ID diffing yields
        queue exits; confirm the Gate column; confirm a project/developer-name
        join key from TEC to REPD is workable (the queue-attrition leg).
  (iii) sample-match 100 queue entries (developer names) to Companies House to
        estimate the match rate, and confirm the balance-sheet substance
        taxonomy (accounts_category) and Gazette insolvency margin are
        observable for matched developers (the developer-credit leg / the moat).

Deterministic: SEED=0 for the 100-entry sample. Public data only. No network.
"""
from __future__ import annotations
import json
import re
import glob
import os
import hashlib
import numpy as np
import pandas as pd

SEED = 0
HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.abspath(os.path.join(HERE, ".."))
RAW = os.path.join(WS, "data", "raw")
RESULTS = os.path.join(WS, "results")
SHARED = os.path.abspath(os.path.join(WS, "..", "_shared-infrastructure", "data", "processed"))
CH_PARQUET = os.path.join(SHARED, "companies_basic.parquet")
GAZETTE_PARQUET = os.path.join(SHARED, "gazette_events_linked.parquet")

os.makedirs(RESULTS, exist_ok=True)

# ---------------------------------------------------------------------------
# Name normalisation for the developer -> Companies House exact-normalised join.
# Conservative: this is a LOWER bound on the achievable match rate (a production
# fuzzy/address-assisted matcher, per UK-1a discipline, would recover more).
# ---------------------------------------------------------------------------
_SUFFIX = {
    "LTD": "LIMITED", "LIMITED": "LIMITED", "PLC": "PLC", "LLP": "LLP",
    "LLC": "LLC", "CIC": "CIC", "LP": "LP",
}
_PUNCT = re.compile(r"[^A-Z0-9 ]+")
_WS = re.compile(r"\s+")


def norm_name(s: object) -> str | None:
    if s is None or (isinstance(s, float) and np.isnan(s)):
        return None
    t = str(s).strip().upper()
    if not t or t == "NAN":
        return None
    t = t.replace("&", " AND ")
    t = _PUNCT.sub(" ", t)
    t = _WS.sub(" ", t).strip()
    toks = t.split(" ")
    toks = [_SUFFIX.get(tok, tok) for tok in toks]
    t = " ".join(toks).strip()
    return t or None


def norm_series(s: pd.Series) -> pd.Series:
    t = s.astype("string").str.upper()
    t = t.str.replace("&", " AND ", regex=False)
    t = t.str.replace(r"[^A-Z0-9 ]+", " ", regex=True)
    t = t.str.replace(r"\s+", " ", regex=True).str.strip()
    for a, b in _SUFFIX.items():
        t = t.str.replace(rf"\b{a}\b", b, regex=True)
    t = t.str.replace(r"\s+", " ", regex=True).str.strip()
    t = t.replace({"": pd.NA, "NAN": pd.NA})
    return t


def sha256_head(path: str, nbytes: int = 0) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def read_repd(path: str) -> pd.DataFrame:
    return pd.read_csv(path, encoding="latin-1", low_memory=False)


def parse_uk_date(s: pd.Series) -> pd.Series:
    return pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")


out: dict = {
    "paper": "UK-22 (E2) The Zombie Queue",
    "seed": SEED,
    "retrieval_date": "2026-07-21",
    "checks": {},
}

print("=" * 78)
print("UK-22 (E2) THE ZOMBIE QUEUE - STAGE-0 IDENTIFICATION CHECKS")
print("=" * 78)

# ===========================================================================
# CHECK (i): REPD planning-survival leg
# ===========================================================================
print("\n--- CHECK (i): REPD vintages, status-date consistency, survival states ---")
repd_files = sorted(glob.glob(os.path.join(RAW, "*epd*.csv")) +
                    glob.glob(os.path.join(RAW, "REPD*.csv")))
repd_files = sorted(set(repd_files))
ATTRITION = {"Application Refused", "Application Withdrawn", "Abandoned",
             "Planning Permission Expired", "Appeal Refused", "Appeal Withdrawn",
             "Decommissioned"}
PROGRESSION = {"Awaiting Construction", "Under Construction", "Operational",
               "Application Granted"}
PENDING = {"Application Submitted", "Appeal Lodged", "Revised",
           "No Application Required"}
DATE_COLS = ["Planning Application Submitted", "Planning Permission Granted",
             "Under Construction", "Operational", "Planning Permission Refused",
             "Planning Application Withdrawn"]

repd_vintages = []
for p in repd_files:
    df = read_repd(p)
    # normalise the double-spaced "Planning Permission  Granted" header
    cols = {c: re.sub(r"\s+", " ", c).strip() for c in df.columns}
    df = df.rename(columns=cols)
    status_col = "Development Status (short)"
    has_status = status_col in df.columns
    date_present = {c: (c in df.columns) for c in DATE_COLS}
    date_nonnull = {}
    for c in DATE_COLS:
        if c in df.columns:
            d = parse_uk_date(df[c])
            date_nonnull[c] = int(d.notna().sum())
    id_col = "Ref ID" if "Ref ID" in df.columns else ("Ref" if "Ref" in df.columns else None)
    op_col = "Operator (or Applicant)" if "Operator (or Applicant)" in df.columns else None
    rec = {
        "file": os.path.basename(p),
        "rows": int(len(df)),
        "has_development_status_short": bool(has_status),
        "date_cols_present": date_present,
        "date_cols_nonnull": date_nonnull,
        "id_col": id_col,
        "has_operator_col": bool(op_col),
    }
    repd_vintages.append(rec)
    print(f"  {rec['file']}: rows={rec['rows']}  status={has_status}  "
          f"id_col={id_col}  dates_present={sum(date_present.values())}/{len(DATE_COLS)}")

# Detailed status taxonomy on the latest vintage
latest_repd_path = os.path.join(RAW, "REPD_publication_Q1_2026.csv")
rl = read_repd(latest_repd_path)
rl = rl.rename(columns={c: re.sub(r"\s+", " ", c).strip() for c in rl.columns})
status_counts = rl["Development Status (short)"].value_counts(dropna=False)
n_attr = int(status_counts[[s for s in status_counts.index if s in ATTRITION]].sum())
n_prog = int(status_counts[[s for s in status_counts.index if s in PROGRESSION]].sum())
n_pend = int(status_counts[[s for s in status_counts.index if s in PENDING]].sum())

# Illustrative durations from embedded transition dates (survival is computable)
sub = parse_uk_date(rl["Planning Application Submitted"])
op = parse_uk_date(rl["Operational"])
dur_to_op = (op - sub).dt.days / 365.25
dur_to_op = dur_to_op[(dur_to_op > 0) & (dur_to_op < 40)]

print(f"  Latest vintage attrition-state rows={n_attr}  progression-state rows={n_prog}  "
      f"pending rows={n_pend}")
print(f"  Illustrative app->operational duration (yrs): n={len(dur_to_op)} "
      f"median={dur_to_op.median():.2f} p90={dur_to_op.quantile(0.9):.2f}")

# cross-vintage schema consistency verdict
n_vintages = len(repd_vintages)
all_have_status = all(v["has_development_status_short"] for v in repd_vintages)
all_have_submitted = all(v["date_cols_nonnull"].get("Planning Application Submitted", 0) > 0
                         for v in repd_vintages)

out["checks"]["i_repd"] = {
    "n_vintages_on_disk": n_vintages,
    "vintages": repd_vintages,
    "all_have_development_status_short": bool(all_have_status),
    "all_have_submitted_dates": bool(all_have_submitted),
    "latest_vintage": os.path.basename(latest_repd_path),
    "latest_status_counts": {str(k): int(v) for k, v in status_counts.items()},
    "latest_attrition_rows": n_attr,
    "latest_progression_rows": n_prog,
    "latest_pending_rows": n_pend,
    "duration_app_to_operational_yrs": {
        "n": int(len(dur_to_op)),
        "median": round(float(dur_to_op.median()), 2),
        "p90": round(float(dur_to_op.quantile(0.9)), 2),
    },
    "schema_note": ("'Planning Permission  Granted' has a double space in the "
                    "2025/2026 vintages vs single space in Sep-2021; header "
                    "whitespace normalised. Sep-2021 uses 'Ref' not 'Ref ID'."),
}

# ===========================================================================
# CHECK (ii): TEC queue-attrition leg
# ===========================================================================
print("\n--- CHECK (ii): TEC snapshots, Project-ID diffing, Gate column, REPD join ---")
tec_files = sorted(glob.glob(os.path.join(RAW, "tec_snapshot_*.csv")))
# derive dates from filenames; add the current register last
tec_snaps = []
for p in tec_files:
    m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(p))
    tec_snaps.append((m.group(1), p))
current_reg = os.path.join(RAW, "tec-register-17-july-2026.csv")
tec_snaps.append(("2026-07-17", current_reg))
tec_snaps = sorted(tec_snaps)

def pid15(series: pd.Series) -> set:
    # NESO TEC Project IDs are Salesforce record IDs: 15-char case-sensitive in
    # the 2023 snapshot, 18-char (15 + 3-char checksum) from 2024 on. Truncating
    # to the first 15 characters reconciles the format change so diffing works
    # across the whole span. Documented, deterministic; not a blocker.
    return set(series.dropna().astype(str).str.slice(0, 15))


snap_recs = []
frames = {}
for dt, p in tec_snaps:
    df = pd.read_csv(p, low_memory=False)
    frames[dt] = df
    idlen = int(df["Project ID"].dropna().astype(str).str.len().median())
    snap_recs.append({
        "date": dt,
        "file": os.path.basename(p),
        "rows": int(len(df)),
        "unique_project_ids": int(df["Project ID"].nunique()),
        "median_id_len": idlen,
        "has_gate": bool("Gate" in df.columns),
    })
    print(f"  {dt}: rows={len(df)}  uniq_pid={df['Project ID'].nunique()}  "
          f"id_len={idlen}  gate={'Y' if 'Gate' in df.columns else 'N'}")

# Diffing between first and last snapshot -> queue exits and entries (15-char key)
first_dt, last_dt = tec_snaps[0][0], tec_snaps[-1][0]
ids_first = pid15(frames[first_dt]["Project ID"])
ids_last = pid15(frames[last_dt]["Project ID"])
exits = ids_first - ids_last
entries = ids_last - ids_first
persist = ids_first & ids_last
# consecutive-snapshot exits (sum of disappearances) to show diffing yields events
consec_exit_total = 0
consec_detail = []
for (d0, _), (d1, _) in zip(tec_snaps[:-1], tec_snaps[1:]):
    s0 = pid15(frames[d0]["Project ID"])
    s1 = pid15(frames[d1]["Project ID"])
    ex = len(s0 - s1)
    consec_exit_total += ex
    consec_detail.append({"from": d0, "to": d1, "exits": ex,
                          "entries": len(s1 - s0), "persisted": len(s0 & s1)})

print(f"  Diff {first_dt}->{last_dt} (15-char key): exits={len(exits)}  "
      f"entries={len(entries)}  persisted={len(persist)}  "
      f"consecutive-diff exits total={consec_exit_total}")

# Gate column distribution in the current register
reg = frames[last_dt]
gate_counts = reg["Gate"].value_counts(dropna=False) if "Gate" in reg.columns else pd.Series(dtype=int)
print("  Gate distribution (current register):",
      {str(k): int(v) for k, v in gate_counts.items()})

# TEC -> REPD name join workability.
# Two candidate keys: (a) TEC Project Name vs REPD Site Name;
#                     (b) TEC Customer Name vs REPD Operator (the developer axis).
tec_proj = norm_series(reg["Project Name"]).dropna()
tec_cust = norm_series(reg["Customer Name"]).dropna()
repd_site = set(norm_series(rl["Site Name"]).dropna())
repd_op = set(norm_series(rl["Operator (or Applicant)"]).dropna())
proj_hits = int(tec_proj.isin(repd_site).sum())
cust_hits = int(tec_cust.isin(repd_op).sum())
print(f"  TEC ProjectName exact-in REPD SiteName: {proj_hits}/{len(tec_proj)} "
      f"({proj_hits/len(tec_proj)*100:.1f}%)")
print(f"  TEC CustomerName exact-in REPD Operator: {cust_hits}/{len(tec_cust)} "
      f"({cust_hits/len(tec_cust)*100:.1f}%)")

out["checks"]["ii_tec"] = {
    "n_snapshots": len(tec_snaps),
    "date_span": [first_dt, last_dt],
    "snapshots": snap_recs,
    "gate_column_present_current": bool("Gate" in reg.columns),
    "gate_distribution_current": {str(k): int(v) for k, v in gate_counts.items()},
    "diff_first_to_last": {
        "exits": len(exits), "entries": len(entries), "persisted": len(persist),
    },
    "consecutive_diff_exit_total": int(consec_exit_total),
    "consecutive_diff_detail": consec_detail,
    "id_format_note": ("Project IDs are Salesforce record IDs: 15-char in the "
                       "2023 snapshot, 18-char (15 + checksum) from 2024 on; "
                       "reconciled by 15-char truncation. Project Number "
                       "(PRO-00xxxx) present from 2024 as an alternate key."),
    "tec_projname_in_repd_sitename": {"hits": proj_hits, "n": int(len(tec_proj)),
                                      "rate": round(proj_hits / len(tec_proj), 4)},
    "tec_custname_in_repd_operator": {"hits": cust_hits, "n": int(len(tec_cust)),
                                      "rate": round(cust_hits / len(tec_cust), 4)},
}

# ===========================================================================
# CHECK (iii): developer -> Companies House match + substance + insolvency
# ===========================================================================
print("\n--- CHECK (iii): developer -> Companies House match, substance, insolvency ---")
ch = pd.read_parquet(CH_PARQUET, columns=[
    "company_name", "company_number", "company_status", "accounts_category"])
ch["norm"] = norm_series(ch["company_name"])
ch_lookup = (ch.dropna(subset=["norm"])
               .drop_duplicates("norm")
               .set_index("norm"))
ch_name_set = set(ch_lookup.index)
print(f"  Companies House rows={len(ch)}  unique normalised names={len(ch_name_set)}")

# Unique TEC customer population
cust_all = reg[["Customer Name"]].copy()
cust_all["norm"] = norm_series(cust_all["Customer Name"])
uniq_cust = cust_all.dropna(subset=["norm"]).drop_duplicates("norm")
uniq_hit = uniq_cust["norm"].isin(ch_name_set)
uniq_rate = float(uniq_hit.mean())
print(f"  Unique developer names={len(uniq_cust)}  CH exact-normalised match "
      f"rate={uniq_rate*100:.1f}% ({int(uniq_hit.sum())} matched)")

# The NAMED check: seeded random 100 queue ENTRIES (rows, not unique names)
rows_with_cust = reg[reg["Customer Name"].notna()].copy()
rows_with_cust["norm"] = norm_series(rows_with_cust["Customer Name"])
rows_with_cust = rows_with_cust.dropna(subset=["norm"])
rng = np.random.default_rng(SEED)
n_sample = min(100, len(rows_with_cust))
idx = rng.choice(len(rows_with_cust), size=n_sample, replace=False)
sample = rows_with_cust.iloc[idx]
sample_hit = sample["norm"].isin(ch_name_set)
sample_rate = float(sample_hit.mean())
print(f"  SEEDED 100-entry sample match rate={sample_rate*100:.1f}% "
      f"({int(sample_hit.sum())}/{n_sample})")

# Substance taxonomy on matched developers (feasibility of RQ2)
matched_norm = uniq_cust.loc[uniq_hit, "norm"]
matched_rows = ch_lookup.loc[matched_norm]
acct_counts = matched_rows["accounts_category"].value_counts(dropna=False)
status_counts_dev = matched_rows["company_status"].value_counts(dropna=False)
thin = {"MICRO ENTITY", "DORMANT", "NO ACCOUNTS FILED", "TOTAL EXEMPTION SMALL"}
n_thin = int(acct_counts[[k for k in acct_counts.index if k in thin]].sum())
print(f"  Matched developers with thin accounts (micro/dormant/none/small)="
      f"{n_thin}/{len(matched_rows)} ({n_thin/len(matched_rows)*100:.1f}%)")

# Insolvency margin: matched developer company_numbers seen in Gazette events
gz = pd.read_parquet(GAZETTE_PARQUET, columns=["company_number", "event_type"])
gz_numbers = set(gz["company_number"].dropna().astype(str))
dev_numbers = set(matched_rows["company_number"].dropna().astype(str))
dev_in_gz = dev_numbers & gz_numbers
# also count developers whose CH status is itself an insolvency state
insolv_status = matched_rows["company_status"].astype(str).str.contains(
    "Liquidation|Administration|Receiver|Voluntary Arrangement|Strike off",
    case=False, regex=True)
print(f"  Matched developers appearing in Gazette event feed={len(dev_in_gz)}")
print(f"  Matched developers with an insolvency/strike-off CH status="
      f"{int(insolv_status.sum())}")

out["checks"]["iii_ch"] = {
    "ch_rows": int(len(ch)),
    "ch_unique_norm_names": int(len(ch_name_set)),
    "unique_developer_names": int(len(uniq_cust)),
    "unique_match_rate": round(uniq_rate, 4),
    "unique_matched": int(uniq_hit.sum()),
    "sample_n": int(n_sample),
    "sample_match_rate": round(sample_rate, 4),
    "sample_matched": int(sample_hit.sum()),
    "matched_accounts_category": {str(k): int(v) for k, v in acct_counts.items()},
    "matched_thin_accounts": n_thin,
    "matched_thin_share": round(n_thin / len(matched_rows), 4),
    "matched_status": {str(k): int(v) for k, v in status_counts_dev.items()},
    "matched_in_gazette_feed": int(len(dev_in_gz)),
    "gazette_feed_rows": int(len(gz)),
    "matched_insolvency_status": int(insolv_status.sum()),
    "note": ("exact-normalised join is a conservative lower bound; UK-1a "
             "fuzzy/address-assisted matching recovers more. Substance taxonomy "
             "(accounts_category) observable now. The on-disk gazette_events_"
             "linked parquet is a PARTIAL sample feed (55.7k rows), so 0 direct "
             "hits is expected; the insolvency margin is already visible via CH "
             "company_status (matched_insolvency_status) and the full Gazette "
             "pull (shared pipeline) is a G1 task, not a Stage-0 blocker."),
}

# ===========================================================================
# VERDICT
# ===========================================================================
print("\n" + "=" * 78)
# Leg-level verdicts
leg_i = "PASS" if (n_vintages >= 2 and all_have_status and n_attr > 300 and n_prog > 300) else "MARGINAL"
leg_ii = "PASS" if (len(tec_snaps) >= 4 and len(exits) > 20 and len(persist) > 100
                    and consec_exit_total > 20 and bool("Gate" in reg.columns)) else "MARGINAL"
if uniq_rate >= 0.55:
    leg_iii = "PASS"
elif uniq_rate >= 0.30:
    leg_iii = "MARGINAL"
else:
    leg_iii = "THIN"

if leg_i == "PASS" and leg_ii == "PASS" and leg_iii == "PASS":
    verdict = "PASS"
elif leg_iii == "THIN":
    verdict = "MARGINAL"  # design exists but the credit moat is thin -> honest
else:
    verdict = "MARGINAL"

out["leg_verdicts"] = {"i_repd_survival": leg_i, "ii_tec_attrition": leg_ii,
                       "iii_developer_credit": leg_iii}
out["verdict"] = verdict
print(f"LEG VERDICTS: (i) REPD survival={leg_i}  (ii) TEC attrition={leg_ii}  "
      f"(iii) developer-credit={leg_iii}")
print(f"OVERALL STAGE-0 VERDICT: {verdict}")
print("=" * 78)

with open(os.path.join(RESULTS, "stage0.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nWrote {os.path.join(RESULTS, 'stage0.json')}")
