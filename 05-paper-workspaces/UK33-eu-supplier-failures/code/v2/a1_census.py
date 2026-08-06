"""A1 attacks K1 (census). Registered condition:
OVERTURNED if pooled_recall < 0.70 or press_share > 0.25.
WEAKENED if pooled_recall in [0.70, 0.85) or press_share in [0.15, 0.25].
Otherwise SURVIVES.
"""
from __future__ import annotations

import html
import re

import pandas as pd

import common as C

# EC answer text. The register names ec_E-000053-2022_asw.html; that file is
# zero bytes on disk. The wayback copy of the same document, listed in
# data/raw/MANIFEST.md with its hash, is used instead. Declared as a deviation.
EC_FILE = C.RAW / "sources" / "ec_E-000053-2022_asw_wb.html"
EC_FILE_REGISTERED = C.RAW / "sources" / "ec_E-000053-2022_asw.html"

# Two-column code table mapping the register's four recall jurisdictions to the
# country names the EC answer uses. Not a candidate list: the four
# jurisdictions are fixed by the register.
EC_COUNTRY = {"NL": "Netherlands", "CZ": "Czech Republic",
              "BE-VL": "Belgium", "FR": "France"}

DE_OFFICIAL_BOUND = 38   # BNetzA Monitoringbericht 2022, cited in the register


def ec_text() -> str:
    src = EC_FILE if EC_FILE.stat().st_size > 0 else EC_FILE_REGISTERED
    t = src.read_text(encoding="utf-8", errors="replace")
    t = re.sub(r"(?is)<(script|style).*?</\1>", " ", t)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t)


def parse_external() -> dict:
    """Parse the named crisis-window failures out of the EC answer."""
    t = ec_text()
    out = {}
    for jur, country in EC_COUNTRY.items():
        m = re.search(re.escape(country) + r"\s*\(([^)]*)\)", t)
        if not m:
            out[jur] = []
            continue
        names = [n.strip() for n in m.group(1).split(",") if n.strip()]
        out[jur] = names
    return out


def run_attack(bundle: dict) -> dict:
    reg = bundle["registry"]
    ext = bundle.get("external") or parse_external()

    cw = C.crisis_rows(reg, "as_recorded")

    per_j, num_tot, den_tot = {}, 0, 0
    for jur, names in ext.items():
        ext_norm = {C.norm_name(n) for n in names}
        reg_norm = {C.norm_name(s)
                    for s in cw[cw["jurisdiction"] == jur]["supplier"]}
        hit = sorted(ext_norm & reg_norm)
        miss = sorted(ext_norm - reg_norm)
        per_j[jur] = {
            "external_names": names,
            "external_n": len(ext_norm),
            "registry_crisis_n": len(reg_norm),
            "matched": hit,
            "matched_n": len(hit),
            "unmatched_external": miss,
            "recall": round(len(hit) / len(ext_norm), 4) if ext_norm else None,
        }
        num_tot += len(hit)
        den_tot += len(ext_norm)

    pooled_recall = num_tot / den_tot if den_tot else float("nan")
    press_share = float((cw["confidence"] == "press").mean()) if len(cw) else 0.0
    # Secondary, reported not adjudicated. The register scores press_share on
    # crisis-window rows, and DE's undated rows are excluded from the window on
    # the as-recorded basis. Every DE row is press-grade, so the same statistic
    # on the basis that counts them is printed beside it. The verdict stays on
    # the registered as-recorded basis.
    cw_u = C.crisis_rows(reg, "undated_in")
    press_share_undated_in = (float((cw_u["confidence"] == "press").mean())
                              if len(cw_u) else 0.0)

    de_named = int((reg["jurisdiction"] == "DE").sum())
    named_share_de = de_named / DE_OFFICIAL_BOUND

    overturned = (pooled_recall < 0.70) or (press_share > 0.25)
    weakened = (0.70 <= pooled_recall < 0.85) or (0.15 <= press_share <= 0.25)

    return {
        "attack": "A1", "claim": "K1",
        "pooled_recall": round(pooled_recall, 4),
        "pooled_numerator": num_tot, "pooled_denominator": den_tot,
        "press_share": round(press_share, 4),
        "press_share_undated_in_secondary": round(press_share_undated_in, 4),
        "crisis_window_rows": int(len(cw)),
        "crisis_window_rows_undated_in": int(len(cw_u)),
        "named_share_DE": round(named_share_de, 4),
        "DE_named_rows": de_named, "DE_official_bound": DE_OFFICIAL_BOUND,
        "per_jurisdiction": per_j,
        "verdict": C.verdict_from(overturned, weakened),
    }


# ------------------------------------------------------------- controls -----
def control_claim_false(bundle: dict) -> dict:
    """Drop every second crisis-window row for NL and CZ in sorted
    (jurisdiction, event_date, supplier) order."""
    b = {k: (v.copy() if isinstance(v, pd.DataFrame) else v)
         for k, v in bundle.items()}
    reg = b["registry"]
    cw = C.crisis_rows(reg, "as_recorded")
    tgt = cw[cw["jurisdiction"].isin(["NL", "CZ"])].sort_values(
        ["jurisdiction", "event_date", "supplier"], kind="mergesort")
    drop_idx = tgt.index[1::2]          # every second row
    b["registry"] = reg.drop(index=drop_idx).reset_index(drop=True)
    return b


def control_claim_true(bundle: dict) -> dict:
    """Append every external EC-named supplier not already matched, dated
    2021-12-01, confidence register; set confidence register on all
    crisis-window rows."""
    b = {k: (v.copy() if isinstance(v, pd.DataFrame) else v)
         for k, v in bundle.items()}
    reg = b["registry"]
    ext = parse_external()
    cw = C.crisis_rows(reg, "as_recorded")
    add = []
    for jur, names in ext.items():
        have = {C.norm_name(s)
                for s in cw[cw["jurisdiction"] == jur]["supplier"]}
        for n in names:
            if C.norm_name(n) not in have:
                add.append({
                    "jurisdiction": jur, "supplier": n,
                    "event_date": pd.Timestamp("2021-12-01"),
                    "event_type": "licence_withdrawal",
                    "fuel": "electricity+gas", "customers": None,
                    "customers_source": None, "date_semantics": "failure date",
                    "source_file": "positive control", "source": "positive control",
                    "confidence": "register"})
    reg = pd.concat([reg, pd.DataFrame(add)], ignore_index=True)
    inwin = (reg["event_date"].notna() & (reg["event_date"] >= C.W0)
             & (reg["event_date"] <= C.W1))
    reg.loc[inwin, "confidence"] = "register"
    b["registry"] = reg
    return b
