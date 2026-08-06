"""A1 core: the derived-space enumerator, usable on the real panel and on a
synthetic panel with regenerated event labels.

Dimensions are DERIVED, never listed:
  from attacks/derived_space.json (written by a1_derive_space.py):
    h                 03_attack.py:162 range(0,5)
    event-type sets   9x_redteam_fixes.py:525 type_sets dict keys
    pctl thresholds   03_attack.py:421/422 (0.5), 02_headline.py:198/204 (0.8, 0.9)
    n_prior >= 2      03_attack.py:392/394
  from the panel/register step 2:
    leave-one-event-out (12), estimator {MLE, Firth}, risk-set convention
    {headline risk set, case-control}, composition {all, balanced-11},
    control pool {all, >= exiters' minimum within-period percentile}.

Cell retention: >= 6 events and >= 200 control rows (register step 3).
"""

import ast
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v2lib as V  # noqa: E402

CODE = os.path.dirname(HERE)
WS = os.path.dirname(CODE)

MIN_EVENTS = 6
MIN_CONTROLS = 200


# ------------------------------------------------------- derived level sets

def derive_event_types():
    """ast-parse EVENT_TYPE and type_sets out of 9x_redteam_fixes.py."""
    src = open(os.path.join(CODE, "9x_redteam_fixes.py")).read()
    tree = ast.parse(src)
    etype, tset_names = None, None
    for n in tree.body:
        if isinstance(n, ast.Assign) and len(n.targets) == 1 \
                and isinstance(n.targets[0], ast.Name):
            if n.targets[0].id == "EVENT_TYPE":
                etype = ast.literal_eval(n.value)
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and len(n.targets) == 1 \
                and isinstance(n.targets[0], ast.Name) \
                and n.targets[0].id == "type_sets" \
                and isinstance(n.value, ast.Dict):
            tset_names = [ast.literal_eval(k) for k in n.value.keys]
    return etype, tset_names


def type_subset(keys, etype, name):
    if name == "all":
        return list(keys)
    if name == "admin_and_cva_only":
        return [k for k in keys if etype[k] in ("administration",
                                                "cva_wind_down")]
    if name == "drop_cessation_lapse":
        return [k for k in keys if etype[k] != "cessation_lapse"]
    if name == "drop_provident":
        return [k for k in keys if k != "provident personal credit"]
    if name == "drop_amigo":
        return [k for k in keys if k != "amigo"]
    raise KeyError(name)


# ------------------------------------------------------------- fast fitting

def _newton(z, y, maxiter=60, tol=1e-10):
    a, b = 0.0, 0.0
    for _ in range(maxiter):
        eta = a + b * z
        np.clip(eta, -30, 30, out=eta)
        pr = 1.0 / (1.0 + np.exp(-eta))
        r = y - pr
        w = pr * (1.0 - pr)
        g0 = r.sum()
        g1 = (r * z).sum()
        h00 = w.sum()
        h01 = (w * z).sum()
        h11 = (w * z * z).sum()
        det = h00 * h11 - h01 * h01
        if not np.isfinite(det) or abs(det) < 1e-14:
            return a, b, False
        da = (h11 * g0 - h01 * g1) / det
        db = (-h01 * g0 + h00 * g1) / det
        a += da
        b += db
        if not (np.isfinite(a) and np.isfinite(b)):
            return a, b, False
        if max(abs(da), abs(db)) < tol:
            return a, b, True
    return a, b, True


def _firth(z, y, maxiter=200, tol=1e-10):
    a, b = 0.0, 0.0
    for _ in range(maxiter):
        eta = a + b * z
        np.clip(eta, -30, 30, out=eta)
        pr = 1.0 / (1.0 + np.exp(-eta))
        w = pr * (1.0 - pr)
        h00 = w.sum()
        h01 = (w * z).sum()
        h11 = (w * z * z).sum()
        det = h00 * h11 - h01 * h01
        if not np.isfinite(det) or abs(det) < 1e-14:
            return a, b, False
        i00, i01, i11 = h11 / det, -h01 / det, h00 / det
        lev = w * (i00 + 2.0 * i01 * z + i11 * z * z)
        r = y - pr + lev * (0.5 - pr)
        g0 = r.sum()
        g1 = (r * z).sum()
        da = (h11 * g0 - h01 * g1) / det
        db = (-h01 * g0 + h00 * g1) / det
        a += da
        b += db
        if not (np.isfinite(a) and np.isfinite(b)):
            return a, b, False
        if max(abs(da), abs(db)) < tol:
            return a, b, True
    return a, b, True


def _cluster_se_b(z, y, gcode, ng, a, b):
    """Firm-clustered sandwich SE of the slope, statsmodels convention."""
    eta = np.clip(a + b * z, -30, 30)
    pr = 1.0 / (1.0 + np.exp(-eta))
    w = pr * (1.0 - pr)
    h00 = w.sum()
    h01 = (w * z).sum()
    h11 = (w * z * z).sum()
    det = h00 * h11 - h01 * h01
    if not np.isfinite(det) or abs(det) < 1e-14:
        return np.nan
    i00, i01, i11 = h11 / det, -h01 / det, h00 / det
    r = y - pr
    u0 = np.zeros(ng)
    u1 = np.zeros(ng)
    np.add.at(u0, gcode, r)
    np.add.at(u1, gcode, r * z)
    b00 = (u0 * u0).sum()
    b01 = (u0 * u1).sum()
    b11 = (u1 * u1).sum()
    n, k = len(z), 2
    corr = (n - 1.0) / (n - k) * ng / (ng - 1.0)
    # V = Ainv B Ainv ; slope variance = row1 . B . col1
    m0 = i01 * b00 + i11 * b01
    m1 = i01 * b01 + i11 * b11
    v11 = (m0 * i01 + m1 * i11) * corr
    return float(np.sqrt(v11)) if v11 > 0 else np.nan


# -------------------------------------------------------------- panel object

class Panel:
    """Arrays the enumerator needs, for the real panel or a synthetic one.

    event_keys      ordered event names (inherit real types)
    pre_rows[k]     the firm's pre-event row indices, ascending by pidx
    post_rows       rows to drop as post-onset
    exiter_rows     every row of an event firm (for the case-control pool)
    """

    def __init__(self, cc, event_keys, pre_rows, post_rows, exiter_rows):
        self.cc = cc
        self.z = cc["z"].to_numpy(float)
        self.pctl = cc["pctl"].to_numpy(float)
        self.per = cc["pidx"].to_numpy(int)
        self.nprior = None
        self.gcode, self.ng = V.gcodes_of(cc["nk"])
        self.event_keys = list(event_keys)
        self.pre_rows = pre_rows
        self.post_rows = np.asarray(sorted(post_rows), dtype=int)
        self.exiter_rows = np.asarray(sorted(exiter_rows), dtype=int)
        self.n = len(cc)

    def set_nprior(self, arr):
        self.nprior = arr


def real_panel(cc):
    ev, exrows, post = V.build_events(cc)
    keys = list(ev.keys())
    pre = {k: np.asarray(ev[k]["pre_indices"], dtype=int) for k in keys}
    P = Panel(cc, keys, pre, post, exrows)
    P.set_nprior(_n_prior(cc))
    return P


def _n_prior(cc):
    """Number of prior z observations per row within firm (03_attack.py)."""
    s = cc.sort_values(["nk", "pidx"])
    cnt = s.groupby("nk").cumcount().to_numpy()
    out = np.zeros(len(cc), dtype=int)
    out[s.index.to_numpy()] = cnt
    return out


# ------------------------------------------------------------- the enumerator

def enumerate_space(P, etype, tset_names, want_se=False, verbose=False):
    """Full Cartesian product. Returns list of cell dicts.

    Percentile thresholds discovered in (c) subset BOTH cases and controls,
    which is the paper's own big-book convention (03_attack.py:421-422).
    """
    n = P.n
    is_post = np.zeros(n, bool)
    is_post[P.post_rows] = True
    is_exiter = np.zeros(n, bool)
    is_exiter[P.exiter_rows] = True
    nprior_ok = P.nprior >= 2
    nper = int(P.per.max()) + 2

    # base control masks: (risk, pth, nprior)
    base = {}
    for risk in ("case_control", "risk_set"):
        m0 = ~is_post
        if risk == "case_control":
            m0 = m0 & ~is_exiter
        for pth in (None, 0.5, 0.8, 0.9):
            m1 = m0 if pth is None else (m0 & (P.pctl >= pth))
            for npr in (False, True):
                base[(risk, pth, npr)] = (m1 & nprior_ok) if npr else m1

    balanced_keys = [k for k in P.event_keys if len(P.pre_rows[k]) >= 5]

    caserow = {}
    for k in P.event_keys:
        pr = P.pre_rows[k]
        for h in range(5):
            if len(pr) > h:
                caserow[(h, k)] = int(pr[-1 - h])

    cells = []
    for h in range(5):
        for tname in tset_names_all(tset_names):
            tkeys = type_subset(P.event_keys, etype, tname)
            for comp in ("all", "balanced11"):
                ck = tkeys if comp == "all" else [k for k in tkeys
                                                  if k in balanced_keys]
                for loo in [None] + list(P.event_keys):
                    kk = [k for k in ck if k != loo and (h, k) in caserow]
                    if len(kk) < MIN_EVENTS:
                        continue
                    idx0 = np.asarray([caserow[(h, k)] for k in kk], int)
                    for npr in (False, True):
                        keep0 = nprior_ok[idx0] if npr else np.ones(
                            len(idx0), bool)
                        for pth in (None, 0.5, 0.8, 0.9):
                            keep = keep0 if pth is None else (
                                keep0 & (P.pctl[idx0] >= pth))
                            if keep.sum() < MIN_EVENTS:
                                continue
                            sel = idx0[keep]
                            selk = [kk[j] for j in range(len(kk)) if keep[j]]
                            thr = np.full(nper, -np.inf)
                            np.minimum.at(thr, P.per[sel], P.pctl[sel])
                            poolmask = P.pctl >= thr[P.per]
                            for risk in ("case_control", "risk_set"):
                                bm = base[(risk, pth, npr)]
                                for pool in ("all", "ge_event_min_pctl"):
                                    cm = bm if pool == "all" else (
                                        bm & poolmask)
                                    if risk == "risk_set":
                                        cm = cm.copy()
                                        cm[sel] = False
                                    nc = int(cm.sum())
                                    if nc < MIN_CONTROLS:
                                        continue
                                    zc = P.z[cm]
                                    z = np.concatenate([zc, P.z[sel]])
                                    y = np.zeros(len(z))
                                    y[len(zc):] = 1.0
                                    coord = {
                                        "h": h, "typeset": tname,
                                        "composition": comp, "loo": loo,
                                        "nprior2": npr, "riskset": risk,
                                        "pool": pool, "pctl_thresh": pth,
                                        "events": int(len(sel)),
                                        "controls": nc,
                                        "event_keys": sorted(selk)}
                                    for est in ("mle", "firth"):
                                        a, b, ok = (_newton(z, y)
                                                    if est == "mle"
                                                    else _firth(z, y))
                                        if not ok or not np.isfinite(b) \
                                                or abs(b) > 30:
                                            continue
                                        c = dict(coord)
                                        c["estimator"] = est
                                        c["or"] = float(np.exp(b))
                                        c["beta"] = float(b)
                                        if want_se:
                                            g = np.concatenate(
                                                [P.gcode[cm], P.gcode[sel]])
                                            se = _cluster_se_b(z, y, g,
                                                               P.ng, a, b)
                                            c["se"] = se
                                            if np.isfinite(se):
                                                c["ci_lo"] = float(np.exp(
                                                    b - 1.959963985 * se))
                                                c["ci_hi"] = float(np.exp(
                                                    b + 1.959963985 * se))
                                            else:
                                                c["ci_lo"] = None
                                                c["ci_hi"] = None
                                        cells.append(c)
    if verbose:
        print(f"  cells retained: {len(cells)}")
    return cells


def tset_names_all(tset_names):
    return ["all"] + list(tset_names)


# ------------------------------------------------- synthetic panel generation

def synth_panel(cc, real_P, rng, beta_log_or, redraw_keys=None,
                offset=-6.0):
    """Regenerate event identities on the real row/period structure.

    Each real event's period keeps one event; the identity is drawn from a
    logistic model in z (weight proportional to the logistic probability),
    or uniformly over active firms when the key is in `redraw_keys`.
    """
    per = cc["pidx"].to_numpy(int)
    z = cc["z"].to_numpy(float)
    nk = cc["nk"].to_numpy()
    rows_by_firm = {}
    for i, f in enumerate(nk):
        rows_by_firm.setdefault(f, []).append(i)
    rows_by_firm = {f: np.asarray(sorted(v, key=lambda r: per[r]))
                    for f, v in rows_by_firm.items()}

    keys, pre, post, exrows = [], {}, [], set()
    used = set()
    for k in real_P.event_keys:
        t = per[real_P.pre_rows[k][-1]]
        cand = np.where(per == t)[0]
        cand = np.asarray([c for c in cand if nk[c] not in used])
        if not len(cand):
            continue
        if redraw_keys is not None and k in redraw_keys:
            pick = int(rng.choice(cand))
        else:
            eta = offset + beta_log_or * z[cand]
            w = 1.0 / (1.0 + np.exp(-np.clip(eta, -30, 30)))
            w = w / w.sum()
            pick = int(rng.choice(cand, p=w))
        f = nk[pick]
        used.add(f)
        fr = rows_by_firm[f]
        pr = fr[per[fr] <= t]
        po = fr[per[fr] > t]
        keys.append(k)
        pre[k] = pr
        post.extend(po.tolist())
        exrows |= set(fr.tolist())
    P = Panel(cc, keys, pre, post, exrows)
    P.set_nprior(real_P.nprior)
    return P
