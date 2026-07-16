#!/usr/bin/env python3
"""UK-1 stage 02: registered-office concentration + EPC premises <-> company match.

This stage implements the paper's central identification problem. Companies
House publishes the REGISTERED OFFICE, which for a large share of companies is
an accountant's or formation agent's address, not the trading premises. An EPC
describes a physical building. Joining the two on address therefore matches a
firm to its agent's building whenever the registered office is an agent.

Inputs
  data/processed/epc_premises.parquet                     (stage 01)
  _shared-infrastructure/data/raw/BasicCompanyDataAsOneFile-2026-07-01.zip

  NOTE ON THE SHARED ARTEFACT: _shared-infrastructure/data/processed/
  companies_basic.parquet keeps only RegAddress.AddressLine1. Address matching
  needs AddressLine2 (and RegAddress.CareOf is a direct agent signal), so this
  stage re-reads the raw zip with the extra columns rather than rebuilding the
  shared artefact. Row count is asserted against the shared figure (5,734,779)
  as a cross-check.

Outputs
  data/processed/ch_addresses.parquet          company -> normalised reg address
  data/processed/regoffice_concentration.parquet  reg_addr_key -> n_companies
  data/processed/epc_company_matches.parquet   premises_key x company_number
  data/processed/02_match_stats.json           every count this stage reports

Match tiers (blocking on exact normalised postcode throughout):
  T1 exact    normalised full address strings are identical.
  T2 number   same primary building number AND >=1 shared alphabetic token
              (street/building name), when the EPC address carries a number.
  Unmatched premises are reported, not dropped silently.

  UPRN IS NOT USABLE FOR THIS JOIN: Companies House publishes no UPRN, and no
  open UPRN<->company crosswalk exists (AddressBase is licensed). UPRN is used
  in stage 01 for premises identity only. This is recorded in BLOCKERS.md.

Run:  .venv/bin/python code/02_match.py
"""
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    CH_BASIC_ZIP,
    PROC,
    RULE_VERSION,
    SECTION_LABEL,
    norm_address,
    norm_postcode,
    floor_level,
    has_care_of_text,
    primary_number,
    sic_section,
    unit_number,
)

SHARED_EXPECTED_ROWS = 5_734_779  # from _shared-infrastructure/docs/INFRASTRUCTURE.md
CHUNK = 200_000

CH_KEEP = {
    "CompanyName": "company_name",
    "CompanyNumber": "company_number",
    "RegAddress.CareOf": "care_of",
    "RegAddress.POBox": "po_box",
    "RegAddress.AddressLine1": "address_line1",
    "RegAddress.AddressLine2": "address_line2",
    "RegAddress.PostTown": "post_town",
    "RegAddress.PostCode": "postcode",
    "CompanyCategory": "company_category",
    "CompanyStatus": "company_status",
    "DissolutionDate": "dissolution_date",
    "IncorporationDate": "incorporation_date",
    "Accounts.AccountCategory": "accounts_category",
    "SICCode.SicText_1": "sic_text_1",
}

CH_SCHEMA = pa.schema([
    pa.field("company_number", pa.string()),
    pa.field("company_name", pa.string()),
    pa.field("company_status", pa.string()),
    pa.field("company_category", pa.string()),
    pa.field("accounts_category", pa.string()),
    pa.field("incorporation_date", pa.timestamp("us")),
    pa.field("dissolution_date", pa.timestamp("us")),
    pa.field("sic_code_1", pa.string()),
    pa.field("sic_section", pa.string()),
    pa.field("postcode", pa.string()),
    pa.field("post_town", pa.string()),
    pa.field("addr_norm", pa.string()),
    pa.field("primary_number", pa.string()),
    pa.field("unit_number", pa.string()),
    pa.field("floor_level", pa.string()),
    pa.field("reg_addr_key", pa.string()),
    pa.field("has_care_of", pa.bool_()),
    pa.field("care_of_in_text", pa.bool_()),
    pa.field("has_po_box", pa.bool_()),
])


def parse_ch() -> pd.DataFrame:
    """Stream the CH basic zip, keeping the address fields UK-1 needs."""
    out_path = PROC / "ch_addresses.parquet"
    if out_path.exists():
        # Reuse the cache only if it is COMPLETE and was built by the CURRENT
        # normalisation rule. A partial write once produced a 0-row file that
        # sailed through an exists()-only check; and a rule edit against a
        # stale cache would silently corrupt every match rate we report.
        md = pq.ParquetFile(out_path).metadata
        kv = (md.metadata or {}).get(b"uk1_rule_version", b"").decode()
        if md.num_rows == SHARED_EXPECTED_ROWS and kv == RULE_VERSION:
            print(f"  reusing {out_path.name} ({md.num_rows:,} rows, rule {kv})")
            return pd.read_parquet(out_path)
        print(f"  rebuilding {out_path.name} (rows={md.num_rows:,} vs "
              f"{SHARED_EXPECTED_ROWS:,}; rule='{kv}' vs '{RULE_VERSION}')")
        out_path.unlink()

    zf = zipfile.ZipFile(CH_BASIC_ZIP)
    member = zf.infolist()[0].filename
    schema = CH_SCHEMA.with_metadata({b"uk1_rule_version": RULE_VERSION.encode()})
    writer = pq.ParquetWriter(out_path, schema, compression="zstd")
    total = 0
    with zf.open(member) as fh:
        reader = pd.read_csv(fh, dtype=str, chunksize=CHUNK, keep_default_na=False,
                             low_memory=False)
        for chunk in reader:
            chunk.columns = [c.strip() for c in chunk.columns]  # CH ships ' CompanyNumber'
            d = chunk[[c for c in CH_KEEP if c in chunk.columns]].rename(columns=CH_KEEP)
            o = pd.DataFrame(index=d.index)
            o["company_number"] = d["company_number"].str.strip().str.upper()
            o["company_name"] = d["company_name"].str.strip()
            o["company_status"] = d["company_status"].str.strip()
            o["company_category"] = d["company_category"].str.strip()
            o["accounts_category"] = d["accounts_category"].str.strip()
            o["incorporation_date"] = pd.to_datetime(
                d["incorporation_date"].str.strip(), errors="coerce", format="%d/%m/%Y")
            o["dissolution_date"] = pd.to_datetime(
                d["dissolution_date"].str.strip(), errors="coerce", format="%d/%m/%Y")
            sic = d["sic_text_1"].str.extract(r"^(\d{4,5})", expand=False)
            o["sic_code_1"] = sic
            o["sic_section"] = [sic_section(c) for c in sic]
            pcs = [norm_postcode(p) for p in d["postcode"]]
            o["postcode"] = pd.array(pcs, dtype="string")
            o["post_town"] = d["post_town"].str.strip().str.upper()
            an = [norm_address(a1, a2) for a1, a2 in
                  zip(d["address_line1"], d["address_line2"])]
            o["addr_norm"] = pd.array(an, dtype="string")
            o["primary_number"] = pd.array([primary_number(a) for a in an], dtype="string")
            o["unit_number"] = pd.array([unit_number(a) for a in an], dtype="string")
            o["floor_level"] = pd.array([floor_level(a) for a in an], dtype="string")
            o["care_of_in_text"] = [has_care_of_text(a) for a in an]
            o["reg_addr_key"] = pd.array(
                [(p + "|" + a) if (p and a) else None for p, a in zip(pcs, an)],
                dtype="string")
            o["has_care_of"] = d["care_of"].str.strip().ne("")
            o["has_po_box"] = d["po_box"].str.strip().ne("")
            o = o.replace({"": None})
            writer.write_table(pa.Table.from_pandas(o, schema=schema,
                                                    preserve_index=False))
            total += len(o)
            if total % 1_000_000 == 0:
                print(f"    {total:,} companies", flush=True)
    writer.close()
    print(f"  wrote {out_path.name}: {total:,} companies")
    return pd.read_parquet(out_path)


def main() -> None:
    stats: dict = {}
    print("Parsing Companies House registered addresses ...")
    ch = parse_ch()
    stats["ch_rows"] = len(ch)
    stats["ch_rows_expected_shared"] = SHARED_EXPECTED_ROWS
    stats["ch_rows_match_shared_artefact"] = bool(len(ch) == SHARED_EXPECTED_ROWS)
    print(f"CH companies: {len(ch):,} (shared artefact says {SHARED_EXPECTED_ROWS:,})")

    N = len(ch)
    stats["ch_coverage_pct"] = {
        "postcode_usable": round(float(ch["postcode"].notna().mean() * 100), 4),
        "addr_norm_nonempty": round(float(ch["addr_norm"].notna().mean() * 100), 4),
        "reg_addr_key": round(float(ch["reg_addr_key"].notna().mean() * 100), 4),
        "sic_code_1": round(float(ch["sic_code_1"].notna().mean() * 100), 4),
        "has_care_of_structured_field": round(float(ch["has_care_of"].mean() * 100), 4),
        "care_of_written_into_address_text": round(
            float(ch["care_of_in_text"].mean() * 100), 4),
        "floor_named_in_reg_address": round(float(ch["floor_level"].notna().mean() * 100), 4),
        "has_po_box": round(float(ch["has_po_box"].mean() * 100), 4),
    }
    stats["ch_status_counts"] = {str(k): int(v) for k, v in
                                 ch["company_status"].value_counts().head(12).items()}

    # ============================================================ 3(b)
    # REGISTERED-OFFICE CONCENTRATION: how many companies share one address?
    print("\nComputing registered-office concentration ...")
    keyed = ch[ch["reg_addr_key"].notna()].copy()
    conc = keyed.groupby("reg_addr_key", observed=True).agg(
        n_companies=("company_number", "size"),
        n_care_of=("has_care_of", "sum"),
        postcode=("postcode", "first"),
        addr_norm=("addr_norm", "first"),
        example_name=("company_name", "first"),
    ).reset_index()
    conc = conc.sort_values("n_companies", ascending=False)
    pq.write_table(pa.Table.from_pandas(conc, preserve_index=False),
                   PROC / "regoffice_concentration.parquet", compression="zstd")

    nc = conc["n_companies"].to_numpy()
    stats["regoffice"] = {
        "companies_with_reg_addr_key": int(len(keyed)),
        "distinct_reg_addresses": int(len(conc)),
        "mean_companies_per_address": round(float(nc.mean()), 4),
        "median_companies_per_address": float(np.median(nc)),
        "max_companies_per_address": int(nc.max()),
        "p90": float(np.percentile(nc, 90)),
        "p99": float(np.percentile(nc, 99)),
        "p999": float(np.percentile(nc, 99.9)),
        "share_addresses_single_company_pct": round(float((nc == 1).mean() * 100), 4),
    }
    # Share of COMPANIES sitting at addresses above each threshold.
    thresholds = [1, 2, 3, 5, 10, 25, 50, 100, 250, 500, 1000]
    tot_comp = int(nc.sum())
    stats["regoffice"]["companies_total_at_keyed_addresses"] = tot_comp
    stats["regoffice"]["threshold_table"] = []
    for t in thresholds:
        addr_gt = conc[conc["n_companies"] > t]
        comp_gt = int(addr_gt["n_companies"].sum())
        stats["regoffice"]["threshold_table"].append({
            "N": t,
            "addresses_hosting_gt_N": int(len(addr_gt)),
            "companies_at_those_addresses": comp_gt,
            "share_of_companies_pct": round(comp_gt / tot_comp * 100, 4),
            "companies_retained_if_drop_gt_N": tot_comp - comp_gt,
            "share_retained_pct": round((tot_comp - comp_gt) / tot_comp * 100, 4),
        })
    # Top hosting addresses (the agent signature).
    top = conc.head(25)[["n_companies", "postcode", "addr_norm", "n_care_of"]]
    stats["regoffice"]["top25_addresses"] = [
        {"n_companies": int(r.n_companies), "postcode": r.postcode,
         "addr_norm": r.addr_norm, "n_care_of": int(r.n_care_of)}
        for r in top.itertuples()
    ]
    # Concentration by postcode too (agents sometimes vary the address string).
    pc_conc = keyed.groupby("postcode", observed=True).size()
    stats["regoffice"]["by_postcode"] = {
        "distinct_postcodes": int(len(pc_conc)),
        "max_companies_per_postcode": int(pc_conc.max()),
        "median": float(pc_conc.median()),
        "p99": float(np.percentile(pc_conc.to_numpy(), 99)),
    }
    print(f"  distinct registered addresses: {len(conc):,}")
    print(f"  max companies at one address : {int(nc.max()):,}")
    print(f"  top address: {conc.iloc[0]['addr_norm']} ({conc.iloc[0]['postcode']})")

    ch = ch.merge(conc[["reg_addr_key", "n_companies"]], on="reg_addr_key", how="left")
    ch["n_companies_at_address"] = ch["n_companies"].fillna(1).astype("int32")
    ch = ch.drop(columns=["n_companies"])

    # ============================================================ 3(a)
    # MATCH EPC PREMISES -> COMPANIES
    print("\nMatching EPC premises to companies ...")
    prem = pd.read_parquet(PROC / "epc_premises.parquet", columns=[
        "premises_key", "postcode", "addr_norm", "primary_number", "unit_number",
        "floor_level", "asset_rating_band", "floor_area", "property_type",
        "inspection_date", "local_authority_label", "uprn", "key_source",
    ])
    stats["epc_premises_rows"] = len(prem)
    prem_m = prem[prem["postcode"].notna() & prem["addr_norm"].notna() &
                  (prem["addr_norm"] != "")].copy()
    stats["epc_premises_matchable"] = len(prem_m)
    print(f"  premises with usable postcode + address: {len(prem_m):,}")

    ch_m = ch[ch["postcode"].notna() & ch["addr_norm"].notna()].copy()
    stats["ch_matchable"] = len(ch_m)

    # ---- T1: exact normalised address within postcode
    t1 = prem_m[["premises_key", "postcode", "addr_norm", "unit_number",
                 "floor_level"]].merge(
        ch_m[["company_number", "postcode", "addr_norm", "unit_number",
              "floor_level", "n_companies_at_address"]],
        on=["postcode", "addr_norm"], how="inner", suffixes=("_epc", "_ch"))
    t1["addr_epc"] = t1["addr_norm"]
    t1["addr_ch"] = t1["addr_norm"]
    t1["tier"] = "T1_exact"
    print(f"  T1 exact-address pairs: {len(t1):,}")

    # ---- T2: same primary number within postcode + shared alphabetic token
    p2 = prem_m[prem_m["primary_number"].notna()][
        ["premises_key", "postcode", "addr_norm", "primary_number", "unit_number",
         "floor_level"]]
    c2 = ch_m[ch_m["primary_number"].notna()][
        ["company_number", "postcode", "addr_norm", "primary_number",
         "unit_number", "floor_level", "n_companies_at_address"]]
    cand = p2.merge(c2, on=["postcode", "primary_number"], how="inner",
                    suffixes=("_epc", "_ch"))
    print(f"  T2 candidate pairs on (postcode, number): {len(cand):,}")

    def alpha_tokens(s: str) -> set:
        return {t for t in s.split(" ") if not t.isdigit()}

    keep = np.fromiter(
        (len(alpha_tokens(a) & alpha_tokens(b)) > 0
         for a, b in zip(cand["addr_norm_epc"], cand["addr_norm_ch"])),
        dtype=bool, count=len(cand))
    stats["T2_candidates"] = int(len(cand))
    stats["T2_candidates_with_shared_token"] = int(keep.sum())
    t2 = cand[keep].copy()
    t2["addr_epc"] = t2["addr_norm_epc"]
    t2["addr_ch"] = t2["addr_norm_ch"]
    t2["tier"] = "T2_number_token"
    # T2 must not re-report pairs already found by T1.
    t1_pairs = set(zip(t1["premises_key"], t1["company_number"]))
    t2_new = np.fromiter(
        ((pk, cn) not in t1_pairs for pk, cn in zip(t2["premises_key"], t2["company_number"])),
        dtype=bool, count=len(t2))
    t2 = t2[t2_new]
    print(f"  T2 additional pairs: {len(t2):,}")

    cols = ["premises_key", "company_number", "postcode", "tier",
            "n_companies_at_address", "addr_epc", "addr_ch",
            "unit_number_epc", "unit_number_ch",
            "floor_level_epc", "floor_level_ch"]
    matches = pd.concat([t1[cols], t2[cols]], ignore_index=True)
    pq.write_table(pa.Table.from_pandas(matches, preserve_index=False),
                   PROC / "epc_company_matches.parquet", compression="zstd")

    stats["match"] = {
        "pairs_T1": int((matches["tier"] == "T1_exact").sum()),
        "pairs_T2": int((matches["tier"] == "T2_number_token").sum()),
        "pairs_total": int(len(matches)),
        "distinct_premises_matched": int(matches["premises_key"].nunique()),
        "distinct_companies_matched": int(matches["company_number"].nunique()),
        "premises_match_rate_of_matchable_pct": round(
            matches["premises_key"].nunique() / len(prem_m) * 100, 4),
        "premises_match_rate_of_all_premises_pct": round(
            matches["premises_key"].nunique() / len(prem) * 100, 4),
        "company_match_rate_of_register_pct": round(
            matches["company_number"].nunique() / len(ch) * 100, 4),
    }
    # Per-tier rates. T1 is the paper's premises-level match; T2 is retained
    # only as a permissive building-level variant (see floor_disagreement).
    stats["match"]["by_tier"] = {}
    for tier in ["T1_exact", "T2_number_token"]:
        sub = matches[matches["tier"] == tier]
        stats["match"]["by_tier"][tier] = {
            "pairs": int(len(sub)),
            "distinct_premises": int(sub["premises_key"].nunique()),
            "distinct_companies": int(sub["company_number"].nunique()),
            "premises_rate_of_matchable_pct": round(
                sub["premises_key"].nunique() / len(prem_m) * 100, 4),
            "company_rate_of_register_pct": round(
                sub["company_number"].nunique() / len(ch) * 100, 4),
        }

    # ---- PRIMARY ANALYSIS SAMPLE -------------------------------------------
    # T1 (same normalised address string, so same building AND same named
    # floor/unit) AND a registered address hosting <= 5 companies (so the
    # registered office is not a mass-hosting agent). Both conditions are
    # necessary: T1 alone still matches firms to their agent's building.
    t1_only = matches[matches["tier"] == "T1_exact"]
    stats["primary_sample"] = {}
    for n in [1, 2, 3, 5, 10, 25, 50, 100]:
        sub = t1_only[t1_only["n_companies_at_address"] <= n]
        stats["primary_sample"][f"T1_and_addr_le_{n}"] = {
            "pairs": int(len(sub)),
            "distinct_companies": int(sub["company_number"].nunique()),
            "distinct_premises": int(sub["premises_key"].nunique()),
            "pct_of_register": round(sub["company_number"].nunique() / len(ch) * 100, 4),
            "pct_of_epc_premises": round(
                sub["premises_key"].nunique() / len(prem_m) * 100, 4),
        }

    # Postcode-only upper bound: premises whose postcode hosts >=1 company at all.
    ch_pc = set(ch_m["postcode"].dropna().unique())
    pc_hit = prem_m["postcode"].isin(ch_pc)
    stats["match"]["premises_whose_postcode_hosts_any_company"] = int(pc_hit.sum())
    stats["match"]["premises_postcode_hit_rate_pct"] = round(float(pc_hit.mean() * 100), 4)

    # How many companies per matched premises (a premises can host many firms).
    per_prem = matches.groupby("premises_key", observed=True)["company_number"].nunique()
    stats["match"]["companies_per_matched_premises"] = {
        "mean": round(float(per_prem.mean()), 4),
        "median": float(per_prem.median()),
        "max": int(per_prem.max()),
        "share_1_company_pct": round(float((per_prem == 1).mean() * 100), 4),
    }
    # ---- match-quality diagnostics that a referee will ask for
    # (i) how much the shared-token filter actually bites over a bare
    #     (postcode, street number) join. If this is ~0, T2 IS a postcode+number
    #     join and must be described as such rather than dressed up.
    stats["T2_token_filter_bite_pct"] = round(
        100 - stats["T2_candidates_with_shared_token"] / stats["T2_candidates"] * 100, 4)
    # (ii) sub-unit ambiguity: the EPC rates a UNIT inside a building but the
    #      registered office names no unit, so the firm is placed in the BUILDING
    #      and which unit's rating it inherits is not identified.
    epc_has_unit = matches["unit_number_epc"].notna()
    ch_has_unit = matches["unit_number_ch"].notna()
    stats["match"]["unit_ambiguity"] = {
        "pairs_epc_is_subunit": int(epc_has_unit.sum()),
        "pct_pairs_epc_is_subunit": round(float(epc_has_unit.mean() * 100), 4),
        "pairs_epc_subunit_and_ch_no_unit": int((epc_has_unit & ~ch_has_unit).sum()),
        "pct_pairs_epc_subunit_and_ch_no_unit": round(
            float((epc_has_unit & ~ch_has_unit).mean() * 100), 4),
        "pairs_both_units_named_and_equal": int(
            (epc_has_unit & ch_has_unit &
             (matches["unit_number_epc"] == matches["unit_number_ch"])).sum()),
        "pairs_both_units_named_and_differ": int(
            (epc_has_unit & ch_has_unit &
             (matches["unit_number_epc"] != matches["unit_number_ch"])).sum()),
    }
    # (ii-b) FLOOR disagreement. Non-domestic EPCs are commonly lodged per floor
    #        and registered offices commonly name a floor. Where both name one
    #        and they differ, the certificate rates space the company does not
    #        occupy, even though the building is right. This is the sharpest
    #        available evidence that a building-level match is not a premises
    #        match; it is a LOWER bound, since most addresses name no floor.
    ef = matches["floor_level_epc"].notna()
    cf = matches["floor_level_ch"].notna()
    both = ef & cf
    same = both & (matches["floor_level_epc"] == matches["floor_level_ch"])
    stats["match"]["floor_disagreement"] = {
        "pairs_epc_names_floor": int(ef.sum()),
        "pct_pairs_epc_names_floor": round(float(ef.mean() * 100), 4),
        "pairs_ch_names_floor": int(cf.sum()),
        "pct_pairs_ch_names_floor": round(float(cf.mean() * 100), 4),
        "pairs_both_name_a_floor": int(both.sum()),
        "pairs_both_name_same_floor": int(same.sum()),
        "pairs_both_name_different_floor": int((both & ~same).sum()),
        "pct_different_given_both_named": round(
            float((both & ~same).sum() / both.sum() * 100), 4) if int(both.sum()) else None,
    }
    by_tier = {}
    for tier in ["T1_exact", "T2_number_token"]:
        m = matches["tier"] == tier
        b = both & m
        d = (both & ~same) & m
        by_tier[tier] = {
            "pairs_both_name_a_floor": int(b.sum()),
            "pairs_different_floor": int(d.sum()),
            "pct_different_given_both_named": round(
                float(d.sum() / b.sum() * 100), 4) if int(b.sum()) else None,
        }
    stats["match"]["floor_disagreement"]["by_tier"] = by_tier
    # (iii) audit samples for hand-checking precision (exported for inspection)
    rng = np.random.default_rng(20260716)
    for tier in ["T1_exact", "T2_number_token"]:
        sub = matches[matches["tier"] == tier]
        idx = rng.choice(len(sub), size=min(50, len(sub)), replace=False)
        sub.iloc[idx][["premises_key", "company_number", "postcode", "addr_epc",
                       "addr_ch", "unit_number_epc", "unit_number_ch",
                       "floor_level_epc", "floor_level_ch",
                       "n_companies_at_address"]].to_csv(
            PROC / f"audit_sample_{tier}.csv", index=False)
    print("  wrote audit_sample_T1_exact.csv / audit_sample_T2_number_token.csv")

    per_comp = matches.groupby("company_number", observed=True)["premises_key"].nunique()
    stats["match"]["premises_per_matched_company"] = {
        "mean": round(float(per_comp.mean()), 4),
        "max": int(per_comp.max()),
        "share_1_premises_pct": round(float((per_comp == 1).mean() * 100), 4),
    }

    # ============================================================ 3(b)/(c)
    # EXCLUSION-RULE SENSITIVITY on the MATCHED sample.
    print("\nExclusion-rule sensitivity ...")
    stats["exclusion_sensitivity"] = []
    for t in thresholds:
        sub = matches[matches["n_companies_at_address"] <= t]
        stats["exclusion_sensitivity"].append({
            "N": t,
            "rule": f"drop matches at registered addresses hosting > {t} companies",
            "pairs_retained": int(len(sub)),
            "share_pairs_retained_pct": round(len(sub) / len(matches) * 100, 4),
            "distinct_companies_retained": int(sub["company_number"].nunique()),
            "distinct_premises_retained": int(sub["premises_key"].nunique()),
        })

    # ============================================================ 3(c)
    # SELECTION: how do MATCHED firms differ from the register?
    print("Characterising selection ...")
    ch_idx = ch.set_index("company_number")
    matched_ids = pd.Index(matches["company_number"].unique())
    t1_ids = pd.Index(t1_only["company_number"].unique())
    # Firms plausibly AT THEIR OWN TRADING PREMISES: an exact (T1) address match
    # whose registered address is not a multi-company host (N<=5 baseline).
    own_ids = pd.Index(t1_only.loc[t1_only["n_companies_at_address"] <= 5,
                                   "company_number"].unique())

    def profile(ids: pd.Index | None, label: str) -> dict:
        d = ch_idx if ids is None else ch_idx.loc[ch_idx.index.intersection(ids)]
        age = (pd.Timestamp("2026-07-01") - d["incorporation_date"]).dt.days / 365.25
        return {
            "group": label,
            "n": int(len(d)),
            "pct_active": round(float(d["company_status"].eq("Active").mean() * 100), 4),
            "pct_private_ltd": round(float(
                d["company_category"].eq("Private Limited Company").mean() * 100), 4),
            "median_age_years": round(float(age.median()), 4),
            "mean_age_years": round(float(age.mean()), 4),
            "pct_accounts_micro": round(float(
                d["accounts_category"].eq("MICRO ENTITY").mean() * 100), 4),
            "pct_accounts_dormant": round(float(
                d["accounts_category"].eq("DORMANT").mean() * 100), 4),
            "pct_accounts_full": round(float(
                d["accounts_category"].eq("FULL").mean() * 100), 4),
            "pct_accounts_small": round(float(
                d["accounts_category"].eq("SMALL").mean() * 100), 4),
            "pct_has_care_of": round(float(d["has_care_of"].mean() * 100), 4),
            "median_companies_at_reg_address": float(d["n_companies_at_address"].median()),
            "mean_companies_at_reg_address": round(
                float(d["n_companies_at_address"].mean()), 4),
            "pct_at_address_with_gt5_companies": round(float(
                d["n_companies_at_address"].gt(5).mean() * 100), 4),
        }

    stats["selection_profiles"] = [
        profile(None, "all_companies_on_register"),
        profile(matched_ids, "matched_any_tier"),
        profile(t1_ids, "matched_T1_exact"),
        profile(own_ids, "PRIMARY_T1_exact_and_addr_hosts_le5"),
    ]
    # SIC composition, matched vs register.
    def sic_mix(ids: pd.Index | None) -> dict:
        d = ch_idx if ids is None else ch_idx.loc[ch_idx.index.intersection(ids)]
        v = d["sic_section"].value_counts(normalize=True) * 100
        return {str(k): round(float(x), 3) for k, x in v.head(21).items()}

    stats["sic_section_mix_pct"] = {
        "all_companies": sic_mix(None),
        "matched_any_tier": sic_mix(matched_ids),
        "matched_T1": sic_mix(t1_ids),
        "PRIMARY_T1_le5": sic_mix(own_ids),
        "labels": SECTION_LABEL,
    }

    with open(PROC / "02_match_stats.json", "w") as fh:
        json.dump(stats, fh, indent=2, default=str)
    print("\nWrote 02_match_stats.json")


if __name__ == "__main__":
    main()
