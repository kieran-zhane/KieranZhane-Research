"""Run every registered attack, write results/v2_results.json.

Order of work follows the register: A1 first.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import ANL, RES, ROOT, SEED, jdump  # noqa: E402
import a1_metered_basis, a2_premium_factorial, a3_never_activated  # noqa: E402
import a4_manuscript_reconciliation, a5_six_hour_rule  # noqa: E402
import a6_decomposition, a7_moneyness_range  # noqa: E402

WITHDRAWN_STRINGS = [  # withdrawn claims swept by section 10 of the run record
    "40.5", "66.4", "declined its contract", "declined to start",  # withdrawn
    "never once triggered", "98 %", "81 %", "traces to a named CSV",  # withdrawn
]


def pipeline_reproduction() -> dict:
    """Recompute the paper's own premium cell with the v2 machinery, under both
    quantity conventions, so the doubling implied by A1 is a computed number."""
    b = a2_premium_factorial.load_b1610()
    reg = a2_premium_factorial.load_register()
    ph = a2_premium_factorial.plant_hour_panel(b)
    prices = a2_premium_factorial.build_price_panel(
        a2_premium_factorial.load_imrp_sp(), a2_premium_factorial.load_mid_sp())
    idx = a2_premium_factorial.build_index_paths(a2_premium_factorial.load_indexation())
    wins = a2_premium_factorial.window_starts(reg, ph)
    g = a2_premium_factorial.grid(ph, prices, idx, wins,
                                  a2_premium_factorial.AR3_PROJECTS,
                                  a2_premium_factorial.ATTRIB)
    sel = g[(g["window"] == "delivery_year_start") & (g["carve_out"] == "none")
            & (g["price_series"] == "imrp_hourly") & (g["indexation"] == "median")
            & (g["attribution"] == "contracted_over_repd_nameplate")]
    published = float(pd.read_csv(ANL / "ar3_premium_by_plant.csv")["premium_GBPm"].sum())
    out = {r["quantity"]: float(r["premium_GBPm"]) for _, r in sel.iterrows()}
    out["published_pipeline_sum_GBPm"] = published
    out["reproduction_gap_GBPm"] = abs(out["divide_by_2_MW_to_MWh"] - published)
    return out


def docx_body(path: Path) -> str:
    """Extracted text of the journal-formatted .docx, which a text grep misses."""
    import re
    import zipfile
    xml = zipfile.ZipFile(path).read("word/document.xml").decode("utf8")
    return "".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", xml, flags=re.S))


def withdrawal_sweep() -> dict:
    """Repository-wide sweep for every withdrawn number and phrase.

    The v2 run's own records (attacks/, results/, code/v2/) are excluded: they
    quote the withdrawn strings in order to report them, so including them makes
    the sweep report itself instead of the paper. The binary .docx is counted
    separately because a text grep cannot see inside it.
    """
    hits = {}
    for s in WITHDRAWN_STRINGS:
        r = subprocess.run(["grep", "-rIl", "--exclude-dir=.venv", "--exclude-dir=data",
                            "--exclude-dir=v2", "--exclude-dir=attacks",
                            "--exclude-dir=results", "-F", s, str(ROOT)],
                           capture_output=True, text=True)
        files = sorted(Path(x).relative_to(ROOT).as_posix()
                       for x in r.stdout.split("\n") if x)
        hits[s] = files
    body = docx_body(ROOT / "manuscript" / "UK07.docx")
    return dict(text_files=hits,
                docx_counts={s: body.count(s) for s in WITHDRAWN_STRINGS},
                docx_note="manuscript/UK07.docx is binary and is missed by a text "
                          "grep; it must be rebuilt, not edited.")


def main() -> None:
    res = {"paper": "UK-7 renewables-spv-credit", "protocol": "adversarial v2",
           "seed": SEED, "attacks": {}}
    for mod in (a1_metered_basis, a2_premium_factorial, a3_never_activated,
                a4_manuscript_reconciliation, a5_six_hour_rule,
                a6_decomposition, a7_moneyness_range):
        r = mod.main()
        res["attacks"][r["attack"]] = r
        print(f"{r['attack']}: admissible={r['admissible']} "
              f"verdict={r.get('verdict', r.get('verdict_overall', ''))}")
    res["pipeline_reproduction"] = pipeline_reproduction()
    res["withdrawal_sweep"] = withdrawal_sweep()
    RES.mkdir(exist_ok=True)
    (RES / "v2_results.json").write_text(json.dumps(jdump(res), indent=1))
    print("\nwrote", RES / "v2_results.json")
    print("reproduction:", res["pipeline_reproduction"])


if __name__ == "__main__":
    main()
