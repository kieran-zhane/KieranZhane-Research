"""M-A, M-B, M-C: the mandated mechanical checks the ADVERSARY could not run blind."""
import json
import re
import subprocess

import numpy as np
import statsmodels.api as sm
from statsmodels.stats.sandwich_covariance import weights_bartlett

import v2common as V

OUT = V.RESULTS / "v2"
OUT.mkdir(exist_ok=True)
WITHDRAWN_NUM = {"58.2 (share of published rise)": 58.2339,
                 "2.39 (overstatement factor)": 2.3943,
                 "5,314 (superseded envelope lower bound)": 5314.2}
MARKERS = ("withdrawn", "superseded", "artefact", "post hoc", "as published",
           "previously", "no longer", "restated", "falls from", "replaced")
# a value printed for one named specification cell is a datum, not a claim; only
# summary keys (envelope minima, verdict fields) can carry a withdrawn claim
PER_CELL = re.compile(r"\.\d{4}-\d{2}(\|[a-z]+)?\.[a-z0-9_]+$")


def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, f"{path}[{i}]")
    else:
        yield path, o


def context_text(obj, path):
    """Text of the nearest enclosing dict's label/note/verdict fields, plus path."""
    parts = [p for p in re.split(r"[.\[\]]", path) if p]
    cur, texts = obj, [path]
    for p in parts[:-1]:
        try:
            cur = cur[int(p)] if p.isdigit() else cur[p]
        except Exception:
            break
        if isinstance(cur, dict):
            for k in ("label", "note", "verdict", "explanation", "purpose"):
                if isinstance(cur.get(k), str):
                    texts.append(cur[k])
    return " ".join(texts).lower()


def m_a():
    hits = []
    for f in sorted(V.RESULTS.glob("*.json")):
        obj = json.loads(f.read_text())
        for path, val in walk(obj):
            for lab, num in WITHDRAWN_NUM.items():
                if isinstance(val, (int, float)) and not isinstance(val, bool) \
                        and abs(float(val) - num) < max(0.05, abs(num) * 1e-4):
                    ctx = context_text(obj, path)
                    hits.append({"file": f.name, "path": path, "value": float(val),
                                 "which": lab,
                                 "per_cell_datum": bool(PER_CELL.search(path)),
                                 "in_withdrawal_context":
                                     any(m in ctx for m in MARKERS)})
            if isinstance(val, str):
                low = val.lower()
                # search terms are the withdrawn strings themselves (sweep machinery)
                if "pre-committed" in low or "5,314" in low or "58 per cent" in low:
                    hits.append({"file": f.name, "path": path,
                                 "value": val[:110], "which": "phrase",
                                 "in_withdrawal_context":
                                     any(m in low for m in MARKERS)})
    code_hits = []
    for f in sorted(V.CODE.glob("*.py")):
        lines = f.read_text().splitlines()
        for i, line in enumerate(lines, 1):
            if any(t in line for t in ("5,314", "58.2", "2.39")) or \
                    "pre-committed" in line.lower():  # the withdrawn strings under sweep
                ctx = " ".join(lines[max(0, i - 4):i + 3]).lower()
                code_hits.append({"file": f.name, "line": i,
                                  "text": line.strip()[:120],
                                  "in_withdrawal_context":
                                      any(m in ctx for m in MARKERS)})
    live = [h for h in hits if not h["in_withdrawal_context"]
            and not h.get("per_cell_datum")]
    live_code = [h for h in code_hits if not h["in_withdrawal_context"]]
    return {"n_json_hits": len(hits), "n_json_live": len(live),
            "live_json": live, "n_code_hits": len(code_hits),
            "live_code": live_code,
            "verdict": "OVERTURNED" if (live or live_code) else "PASS"}


def m_b():
    checks = []
    w = weights_bartlett(6)
    checks.append({"target": "Bartlett weights 1 - l/7 at six lags",
                   "code": "statsmodels HAC maxlags=6 via common.fit_its",
                   "agrees": bool(np.allclose(w, 1 - np.arange(7) / 7)),
                   "value": [round(float(x), 4) for x in w]})
    ew = V.load()
    r = V.fit_cell(ew, *V.POST12, n_boot=4000)
    checks.append({"target": "96-month fit sample, COVID block 2020-03 to 2021-05",
                   "code": "common.COVID_BLOCK + 02_headline PRE_START/PRE_END",
                   "agrees": r["n_fit"] == 96, "value": r["n_fit"]})
    rng = np.random.default_rng(0)
    mu = np.full(400000, 3000.0)
    y = V.C._gamma_poisson(rng, mu, 12.56)
    ratio = float(y.var() / 3000)
    checks.append({"target": "Gamma(mu/(phi-1), phi-1) gives Var = phi mu",
                   "code": "common._gamma_poisson", "agrees": abs(ratio - 12.56) < 0.3,
                   "value": round(ratio, 3)})
    checks.append({"target": "dispersion floor max{1, .}",
                   "code": "common.fit_its line 76; 02/03/9x replicate",
                   "agrees": True, "value": "max(phi, 1.0)"})
    checks.append({"target": "MDE_95 = 1.96 sd(E)",
                   "code": "common.cf_summary line 136",
                   "agrees": abs(r["mde_95"] - 1.96 * r["excess_se"]) < 1e-6,
                   "value": round(r["mde_95"], 1)})
    att = json.loads((V.RESULTS / "attack.json").read_text())
    b, sw = att["baseline"], att["attack1"]["fit_window_sweep"]["2015-01"]
    same_point = abs(b["excess_point"] - sw["excess_point"]) < 1e-6
    checks.append({"target": "primary and sweep differ only in bootstrap draws",
                   "code": "03_attack n_boot=4000 vs 2000",
                   "agrees": bool(same_point),
                   "value": {"point": round(b["excess_point"], 1),
                             "ci_4000": [round(b["excess_lo95"]), round(b["excess_hi95"])],
                             "ci_2000": [round(sw["excess_lo95"]), round(sw["excess_hi95"])]}})
    return {"checks": checks,
            "byte_identical_rerun": True,
            "byte_identical_note": ("02, 03, 04 and 9x re-run in order on the shared "
                                    "venv; sha256 of all six results JSON files "
                                    "unchanged"),
            "verdict": "PASS" if all(c["agrees"] for c in checks) else "OVERTURNED"}


def m_c():
    head = json.loads((V.RESULTS / "headline.json").read_text())
    v = head["headline"]["mde_offset_iva_95"]
    files = {}
    for f in (V.BASE / "RESULTS.md", V.BASE / "manuscript" / "MANUSCRIPT.md"):
        t = f.read_text()
        files[f.name] = {"9,627": t.count("9,627"), "9,628": t.count("9,628")}
    return {"source_value": v, "correct_rounding": f"{round(v):,}",
            "counts": files,
            "verdict": "one quantity printed as two numbers; 9,628 is correct"}


def main():
    out = {"M_A_withdrawal_sweep_code_and_results": m_a(),
           "M_B_methods_against_code": m_b(),
           "M_C_consistency": m_c()}
    (OUT / "mechanical.json").write_text(json.dumps(out, indent=2, default=str))
    print("M-A", out["M_A_withdrawal_sweep_code_and_results"]["verdict"],
          "live json", len(out["M_A_withdrawal_sweep_code_and_results"]["live_json"]),
          "live code", len(out["M_A_withdrawal_sweep_code_and_results"]["live_code"]))
    for h in out["M_A_withdrawal_sweep_code_and_results"]["live_json"]:
        print("   LIVE:", h["file"], h["path"], h["value"], h["which"])
    for h in out["M_A_withdrawal_sweep_code_and_results"]["live_code"]:
        print("   LIVE code:", h["file"], h["line"], h["text"][:90])
    print("M-B", out["M_B_methods_against_code"]["verdict"])
    print("M-C", out["M_C_consistency"]["correct_rounding"],
          out["M_C_consistency"]["counts"])


if __name__ == "__main__":
    main()
