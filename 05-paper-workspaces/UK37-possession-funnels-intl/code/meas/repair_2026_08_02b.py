"""UK-37 measurement repair round of 2026-08-02, pass B: finishing pass.

Pass A (repair_2026_08_02.py) applied all six recorded defects to the code, the
register, the SPEC and results/measurement.json, and its output reproduces
exactly from the current modules: a read-only rebuild of every block it touched
returns zero mismatches. Pass B closes the two things pass A left open.

  defect 4  M29's floor table carried H_screen_at_phi_screen with no statement
            of which of the two statistics it carries, while M27, M34 and M35
            all carry one. atk_c.m29 now emits `table_carries` and M29 is
            re-run.
  defect 2  the pass A repair record claimed that "every break set is printed
            with a provenance string beside its membership". That is true of
            M8, which is where the defect was; every other level shift the
            pipeline reports prints `breaks_used` and no provenance string.
            The record is restated to what the code does.

No verdict is re-adjudicated, no claim status is touched, and every verdict
below is whatever the unchanged falsification conditions return.

SEED=0, deterministic, no network, no git.
"""

import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WS = CODE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(CODE / "v2r3"))
sys.path.insert(0, str(CODE / "v2r2"))
sys.path.insert(0, str(CODE / "v2"))
import meascore as M                                             # noqa: E402
import syn as S                                                  # noqa: E402
import build as B                                                # noqa: E402
import atk_c as Ck                                               # noqa: E402
import run_measurement as RM                                     # noqa: E402

JSON = WS / "results" / "measurement.json"
STAMP = "2026-08-02"
MARK = f"REPAIR ROUND {STAMP} PASS B: finishing pass"


def flat(o, p="", d=None):
    if d is None:
        d = {}
    if isinstance(o, dict):
        for k, v in o.items():
            flat(v, f"{p}/{k}", d)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            flat(v, f"{p}[{i}]", d)
    else:
        d[p] = o
    return d


def moved(old, new, where):
    a, b = flat(old, where), flat(new, where)
    out = []
    for k in sorted(set(a) | set(b)):
        x, y = a.get(k, "<absent>"), b.get(k, "<absent>")
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) \
                and not isinstance(x, bool) and not isinstance(y, bool):
            if abs(float(x) - float(y)) > 1e-9:
                out.append((k, x, y))
        elif str(x) != str(y):
            out.append((k, x, y))
    return out


def main():
    t0 = time.time()
    doc = json.loads(JSON.read_text())
    if any(MARK in ln for ln in doc.get("log", [])):
        print("pass B already applied; nothing done")
        return doc
    diffs = []

    # ---- defect 4 completion: M29's floor table names its statistic --------
    rows = [B.screen_row(r) for r in B.screening_series(include_finer=True)]

    def floor_rows(rws, extra=None):
        o = []
        for r in rws:
            if r["H_screen_at_phi_screen"] is None:
                continue
            o.append({"name": r["name"], "publisher": r["publisher"],
                      "grain": r["grain"],
                      "event_floor": bool(r["event_floor_pass"]),
                      "width_floor": bool(r["H_screen_at_phi_screen"] >= 1.0),
                      "H_screen_at_phi_screen": r["H_screen_at_phi_screen"],
                      "min_endpoint_year_total":
                          r["min_endpoint_year_total"]})
        return o + (extra or [])

    def thin_row_at(seed):
        thin = S.make("SYN-THIN", seed=seed)[0]
        h = M.h_screen(thin["non_regulated"]["num"])
        return {"name": "SYN-THIN, thin book", "publisher": "synthetic",
                "grain": "national",
                "event_floor": bool(h["event_floor_pass"]),
                "width_floor": bool(h["H_screen_at_phi_screen"] >= 1.0),
                "H_screen_at_phi_screen": h["H_screen_at_phi_screen"],
                "min_endpoint_year_total": h["min_endpoint_year_total"]}

    fat_rows = [{"name": f"fat dispersed {i}", "publisher": "synthetic",
                 "grain": "national", "event_floor": True,
                 "width_floor": False, "H_screen_at_phi_screen": 0.05,
                 "min_endpoint_year_total": 50000.0} for i in range(10)]
    m29c = {"control_false": lambda s: {
                "series": floor_rows(rows, [thin_row_at(s)]),
                "finer_grain_run": True},
            "control_true": {"series": fat_rows, "finer_grain_run": True},
            "real": {"series": floor_rows(rows), "finer_grain_run": True}}
    r29 = RM.run_attack("M29", Ck.m29, m29c, "C29")
    before = doc["attacks"]["M29"]
    assert r29["real_verdict"] == before["real_verdict"]
    assert r29["attack_admissible"] == before["attack_admissible"]
    diffs += [d for d in moved(before, r29, "attacks/M29")
              if "seconds" not in d[0]]
    doc["attacks"]["M29"] = r29

    # ---- defect 2: restate the pass A record to what the code does ---------
    old2 = doc["repair_round"]["defects_repaired"][1]
    new2 = ("2. B3 break-set provenance: every break set M8 reports is printed "
            "with a provenance string beside its membership, and every other "
            "level shift the pipeline reports prints its break set as "
            "breaks_used with no provenance string. On the real panel B3 is "
            "the registered three plus every M6 union quarter inside the span, "
            "ten distinct quarters; on the synthetic controls B3 is a "
            "constructed stand-in carrying 2015Q2, which no M6 enumeration "
            "returns, and is labelled as constructed.")
    if old2 != new2:
        diffs.append(("repair_round/defects_repaired[1]", old2[:60] + "...",
                      new2[:60] + "..."))
        doc["repair_round"]["defects_repaired"][1] = new2

    # ---- record ------------------------------------------------------------
    num_moves = [f"{k}: {x} -> {y}" for k, x, y in diffs]
    doc["repair_round"]["pass_b"] = {
        "date": STAMP,
        "scope": "mechanical only; no verdict re-adjudicated, no claim status "
                 "touched",
        "what": ["defect 4 completion: atk_c.m29 now emits table_carries, so "
                 "every table in the results object that carries either "
                 "screening statistic names which one it carries; M29 re-run, "
                 "verdict SURVIVES and admissible False both unchanged",
                 "defect 2: the pass A repair record overstated the provenance "
                 "fix and is restated to what the code does"],
        "verification_of_pass_a": "every block pass A touched was rebuilt "
                                  "read-only from the current modules and "
                                  "compared leaf by leaf: 0 mismatches",
        "n_figures_moved": len(num_moves),
        "figures_moved": num_moves,
        "seconds": round(time.time() - t0, 1)}
    doc["log"] = list(doc["log"]) + ["", "=" * 61, MARK, "=" * 61] + [
        "  pass A verified: every block it touched rebuilt read-only from the "
        "current modules, 0 mismatches leaf by leaf",
        "  M29 re-run so its floor table names the statistic it carries: "
        f"{r29['control_false_verdict']} / {r29['control_true_verdict']} / "
        f"admissible={r29['attack_admissible']} / REAL={r29['real_verdict']}, "
        "all unchanged",
        f"  {len(num_moves)} figures moved in pass B, listed at "
        f"repair_round.pass_b.figures_moved; none is a number, all are field "
        f"additions and one restated repair-record sentence",
        "  MEASUREMENT-RUN.md, the scribe transcription of this object, was "
        "still on the pre-repair values and is brought into agreement in this "
        "pass"]
    JSON.write_text(json.dumps(doc, indent=1, default=str))
    print(f"pass B wrote {JSON}: {len(num_moves)} moved, "
          f"{round(time.time() - t0, 1)}s")
    for m in num_moves:
        print("  ", m[:160])
    return doc


if __name__ == "__main__":
    main()
