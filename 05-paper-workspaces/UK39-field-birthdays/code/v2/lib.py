"""UK-39 protocol v2 shared machinery for the A1 to A12 attacks.

Nothing here decides a verdict: each attack script owns its registered
falsification condition. This module supplies the estimators the register
fixes in section 4 (D1 and sup-F), the results writer, and the admissibility
bookkeeping demanded by section 1.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

SEED = 0
ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
WS = ROOT / "05-paper-workspaces/UK39-field-birthdays"
RES = WS / "results"
V2 = RES / "v2_results.json"

OVERTURNED = "OVERTURNED"
WEAKENED = "WEAKENED"
SURVIVES = "SURVIVES"


def supf(y, trim: float = 0.15, min_seg: int = 6):
    """sup-F for a single mean shift at an unknown date. Returns (F, k)."""
    y = np.asarray(y, dtype=float)
    n = len(y)
    lo = max(min_seg, int(np.floor(trim * n)))
    hi = n - max(min_seg, int(np.floor(trim * n)))
    if hi <= lo:
        return 0.0, None
    rss0 = float(((y - y.mean()) ** 2).sum())
    best_f, best_k = 0.0, None
    cs = np.cumsum(y)
    cs2 = np.cumsum(y ** 2)
    for k in range(lo, hi):
        n1, n2 = k, n - k
        s1, s2 = cs[k - 1], cs[-1] - cs[k - 1]
        q1, q2 = cs2[k - 1], cs2[-1] - cs2[k - 1]
        rss1 = (q1 - s1 * s1 / n1) + (q2 - s2 * s2 / n2)
        if rss1 <= 0:
            rss1 = 1e-18
        f = (rss0 - rss1) / (rss1 / (n - 2))
        if f > best_f:
            best_f, best_k = f, k
    return float(best_f), best_k


def month_add(month: str, k: int) -> str:
    y, m = int(month[:4]), int(month[5:7])
    t = (y * 12 + (m - 1)) + k
    return f"{t // 12:04d}-{t % 12 + 1:02d}"


def month_diff(a: str, b: str) -> int:
    return (int(a[:4]) * 12 + int(a[5:7]) - 1) - (int(b[:4]) * 12 + int(b[5:7]) - 1)


def d1(series: dict, event_month: str, half: int = 36) -> dict:
    """Register section 4 D1, in percentage points.

    Difference of post-event and pre-event segment means of the monthly
    within-month populated share inside a window of `half` months either side
    of the documented event month. The event month itself is in the POST
    segment, because a schema change in force from that month is in force for
    the certificates or loan-months recorded in it. Months absent from the
    series are absent from the segment (they are not interpolated) and the
    realised segment lengths are reported.
    """
    pre_m = [month_add(event_month, -k) for k in range(half, 0, -1)]
    post_m = [month_add(event_month, k) for k in range(0, half)]
    pre = [series[m] for m in pre_m if m in series]
    post = [series[m] for m in post_m if m in series]
    if not pre or not post:
        return {"error": "empty segment", "n_pre": len(pre), "n_post": len(post)}
    pre_mean = float(np.mean(pre))
    post_mean = float(np.mean(post))
    return {
        "event_month": event_month,
        "window": [pre_m[0], post_m[-1]],
        "n_pre": len(pre), "n_post": len(post),
        "pre_mean_pp": round(100 * pre_mean, 4),
        "post_mean_pp": round(100 * post_mean, 4),
        "d1_pp": round(100 * (post_mean - pre_mean), 4),
    }


def write_result(key: str, obj: dict) -> None:
    cur = {}
    if V2.exists():
        cur = json.loads(V2.read_text())
    cur[key] = obj
    cur["_seed"] = SEED
    V2.write_text(json.dumps(cur, indent=1))


def admissibility(cf: str, ct: str) -> bool:
    return cf == OVERTURNED and ct == SURVIVES


def report(key: str, claim: str, cf: str, ct: str, real: dict,
           real_verdict: str, detail: dict) -> dict:
    adm = admissibility(cf, ct)
    obj = {
        "attack": key, "claim": claim,
        "control_false_verdict": cf,
        "control_true_verdict": ct,
        "attack_admissible": adm,
        "verdict": real_verdict if adm else "INADMISSIBLE",
        "real": real,
        "detail": detail,
    }
    write_result(key, obj)
    print(json.dumps({k: obj[k] for k in
                      ("attack", "claim", "control_false_verdict",
                       "control_true_verdict", "attack_admissible",
                       "verdict")}, indent=1))
    return obj
