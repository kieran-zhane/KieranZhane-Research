"""A7: the scale-and-surge decomposition and the two ladder-shape sentences.

Controls first, then the real panel. Register: Attack A7.

DEVIATION, recorded in attacks/V2-RUN.md. The register asks for ONE control-F
panel on which all three sentences are false: exit from z alone (no separate
scale effect) AND a flat horizon profile. Those two are mutually exclusive by
construction: a flat profile means the covariate five returns earlier predicts
exit as strongly as the current one, which is exactly a persistent-scale
effect. Control-F is therefore run as two arms, each making false the sentences
it can make false, and the same split is applied to control-T.
  F-a  z permuted within period across firms (serial structure destroyed),
       exit from z(tau): conditional scale effect is 1.00 by construction.
  F-b  z_it = L_f + eps_it, exit from L_f: the horizon profile is flat by
       construction, so both comparative sentences are false.
  T-a  real z, exit from log(6.5) z(tau) + log(2.0) scale(tau): g = 2.0.
  T-b  z permuted within period, exit from the register's stated profile
       1.6, 2.1, 1.6, 1.4, 1.1 at h = 0 to 4: the peak at h = 1 is real.
"""

import json
import multiprocessing as mp
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import a7core as C  # noqa: E402
import v2lib as V  # noqa: E402

NREP = 200
NPROC = 5
NBOOT = C.NBOOT
PROFILE = [1.6, 2.1, 1.6, 1.4, 1.1]
OUT = os.path.join(V.RESULTS, "v2_a7.json")

_G = {}


def _init():
    cc = V.load_panel()
    B = C.Boot(cc)
    _G["cc"] = cc
    _G["B"] = B
    _G["ev_periods"] = [int(B.per[B.pre[k][-1]]) for k in B.keys]
    _G["balanced"] = [k for k in B.keys if len(B.pre[k]) >= 5]


def _permute_z_within_period(cc, rng):
    z = cc["z"].to_numpy(float).copy()
    per = cc["pidx"].to_numpy(int)
    for t in np.unique(per):
        ix = np.where(per == t)[0]
        z[ix] = z[ix][rng.permutation(len(ix))]
    d = cc.copy()
    d["z"] = z
    return d


def _latent_panel(cc, rng, sigma_e=0.45):
    """z = L_f + eps, standardised within period. Returns (panel, L by firm)."""
    nk = cc["nk"].to_numpy()
    per = cc["pidx"].to_numpy(int)
    firms = np.unique(nk)
    L = dict(zip(firms, rng.normal(0, 1.0, len(firms))))
    base = np.array([L[f] for f in nk]) + rng.normal(0, sigma_e, len(cc))
    d = cc.copy()
    d["z"] = base
    d["z"] = (d.groupby("pidx")["z"]
              .transform(lambda s: (s - s.mean()) / s.std(ddof=0)))
    return d, L


def _draw_events(d, rng, index, min_prior_rows):
    """One event per real event period, prob proportional to logistic(index),
    distinct firms, firm must have at least min_prior_rows earlier rows."""
    per = d["pidx"].to_numpy(int)
    nk = d["nk"].to_numpy()
    pos = {}
    for f in np.unique(nk):
        rr = np.where(nk == f)[0]
        rr = rr[np.argsort(per[rr])]
        for j, r in enumerate(rr):
            pos[int(r)] = j
    assign, used = {}, set()
    for j, t in enumerate(_G["ev_periods"]):
        cand = [int(r) for r in np.where(per == t)[0]
                if nk[r] not in used and pos[int(r)] >= min_prior_rows
                and np.isfinite(index[r])]
        if not cand:
            continue
        w = 1.0 / (1.0 + np.exp(-np.clip(index[cand], -30, 30)))
        w = w / w.sum()
        pick = int(rng.choice(cand, p=w))
        used.add(nk[pick])
        assign[f"e{j}"] = pick
    return assign


def _limbs(d, assign, seed):
    """Run the three registered limbs on one panel."""
    B = C.Boot(d, assign=assign)
    bal = [k for k in B.keys if len(B.pre[k]) >= 5]
    res = {}
    sb = C.scale_basis(d, assign=assign)
    res["scale"] = C.verdict_scale(sb)
    res["scale_or"] = sb["conditional_scale_or"]
    if len(bal) >= 6:
        specs = [(0, B.keys), (1, B.keys), (0, bal), (4, bal)]
        m = B.paired(specs, seed=seed, nboot=NBOOT)
        _, plo, phi, _ = C.diff_ci(m, 1, 0)
        _, dlo, dhi, _ = C.diff_ci(m, 2, 3)
        _, mlo, mhi, _ = C.diff_ci(m, 0, 2)
        res["peak"] = C.verdict_peak(plo, phi)
        res["decay"] = C.verdict_decay(dlo, dhi, mlo, mhi)
        res["peak_ci"] = [plo, phi]
        res["decay_ci"] = [dlo, dhi]
        res["mixed_minus_balanced_ci"] = [mlo, mhi]
    else:
        res["peak"] = res["decay"] = "NA"
    return res


def _one(args):
    arm, rep, seed = args
    cc = _G["cc"]
    B = _G["B"]
    rng = np.random.default_rng(seed)
    if arm in ("Fa", "Tb"):
        d = _permute_z_within_period(cc, rng)
        z = d["z"].to_numpy(float)
        if arm == "Fa":
            idx = -6.0 + np.log(6.5) * z
        else:
            nk = d["nk"].to_numpy()
            per = d["pidx"].to_numpy(int)
            idx = np.full(len(d), -6.0)
            for f in np.unique(nk):
                rr = np.where(nk == f)[0]
                rr = rr[np.argsort(per[rr])]
                for j, r in enumerate(rr):
                    s = 0.0
                    for h, w in enumerate(PROFILE):
                        if j - h >= 0:
                            s += w * z[rr[j - h]]
                    idx[r] += s
        assign = _draw_events(d, rng, idx, 5)
    elif arm == "Fb":
        d, L = _latent_panel(cc, rng)
        idx = -6.0 + 3.0 * np.array([L[f] for f in d["nk"].to_numpy()])
        assign = _draw_events(d, rng, idx, 5)
    elif arm == "Ta":
        d = cc.copy()
        ds = C.add_scale_surge(d)
        sc = ds["scale"].to_numpy(float)
        z = d["z"].to_numpy(float)
        idx = -6.0 + np.log(6.5) * z + np.log(2.0) * np.nan_to_num(sc)
        assign = _draw_events(d, rng, idx, 5)
    else:
        raise KeyError(arm)
    if len(assign) < 8:
        return {"rep": rep, "arm": arm, "scale": "NA", "peak": "NA",
                "decay": "NA"}
    r = _limbs(d, assign, seed + 7919)
    r["rep"] = rep
    r["arm"] = arm
    return r


def run(arm, seeds, nrep):
    with mp.Pool(NPROC, initializer=_init) as pool:
        return pool.map(_one, [(arm, i, int(seeds[i])) for i in range(nrep)])


def main():
    _init()
    ss = np.random.SeedSequence(0)
    seeds = ss.generate_state(4 * NREP)
    out = {"seed": 0, "nrep": NREP, "nboot": NBOOT, "profile": PROFILE}

    print("CONTROL-F arm a (scale sentence false: serial structure destroyed)")
    fa = run("Fa", seeds[:NREP], NREP)
    nFa = sum(1 for r in fa if r["scale"] == "OVERTURNED")
    print(f"  scale OVERTURNED {nFa}/{NREP} (need >=190)")

    print("CONTROL-F arm b (flat profile: peak and decay sentences false)")
    fb = run("Fb", seeds[NREP:2 * NREP], NREP)
    nFbp = sum(1 for r in fb if r["peak"] == "OVERTURNED")
    nFbd = sum(1 for r in fb if r["decay"] in ("OVERTURNED", "UNTESTED"))
    print(f"  peak OVERTURNED {nFbp}/{NREP}; decay not-SURVIVES {nFbd}/{NREP} "
          f"(need >=190)")

    out["control_F"] = {
        "arm_a_scale_overturned": nFa,
        "arm_b_peak_overturned": nFbp,
        "arm_b_decay_not_survives": nFbd, "need": 190,
        "passes_scale": bool(nFa >= 190),
        "passes_peak": bool(nFbp >= 190),
        "passes_decay": bool(nFbd >= 190)}

    print("CONTROL-T arm a (true conditional scale effect, odds ratio 2.0)")
    ta = run("Ta", seeds[2 * NREP:3 * NREP], NREP)
    nTa = sum(1 for r in ta if r["scale"] == "SURVIVES")
    med_g = float(np.median([r["scale_or"] for r in ta
                             if r.get("scale_or") is not None
                             and np.isfinite(r["scale_or"])]))
    print(f"  scale SURVIVES {nTa}/{NREP} (need >=190); median recovered g "
          f"{med_g:.3f} against a true 2.0")

    print("CONTROL-T arm b (true profile peaking at h = 1)")
    tb = run("Tb", seeds[3 * NREP:], NREP)
    nTbp = sum(1 for r in tb if r["peak"] == "SURVIVES")
    nTbd = sum(1 for r in tb if r["decay"] == "SURVIVES")
    print(f"  peak SURVIVES {nTbp}/{NREP}; decay SURVIVES {nTbd}/{NREP} "
          f"(need >=190)")

    out["control_T"] = {
        "arm_a_scale_survives": nTa, "arm_a_median_g": med_g,
        "arm_b_peak_survives": nTbp, "arm_b_decay_survives": nTbd,
        "need": 190,
        "passes_scale": bool(nTa >= 190),
        "passes_peak": bool(nTbp >= 190),
        "passes_decay": bool(nTbd >= 190)}

    out["admissible_scale"] = bool(out["control_F"]["passes_scale"]
                                   and out["control_T"]["passes_scale"])
    out["admissible_peak"] = bool(out["control_F"]["passes_peak"]
                                  and out["control_T"]["passes_peak"])
    out["admissible_decay"] = bool(out["control_F"]["passes_decay"]
                                   and out["control_T"]["passes_decay"])
    print("ADMISSIBLE scale/peak/decay:", out["admissible_scale"],
          out["admissible_peak"], out["admissible_decay"])

    # ------------------------------------------------------------- real panel
    cc = _G["cc"]
    B = _G["B"]
    bal = _G["balanced"]
    sb = C.scale_basis(cc)
    specs = [(0, B.keys), (1, B.keys), (0, bal), (4, bal)]
    m = B.paired(specs, seed=0, nboot=NBOOT)
    pmed, plo, phi, pn = C.diff_ci(m, 1, 0)
    dmed, dlo, dhi, dn = C.diff_ci(m, 2, 3)
    mmed, mlo, mhi, mn = C.diff_ci(m, 0, 2)
    out["real"] = {
        "scale_basis": sb,
        "ladder_points": {f"h{h}": float(np.exp(B.point(h)))
                          for h in range(5)},
        "balanced_firms": len(bal),
        "peak_diff_log_or_h1_minus_h0": {"median": pmed, "ci": [plo, phi],
                                         "draws": pn},
        "decay_diff_log_or_h0_minus_h4_balanced": {"median": dmed,
                                                   "ci": [dlo, dhi],
                                                   "draws": dn},
        "mixed_minus_balanced_h0": {"median": mmed, "ci": [mlo, mhi],
                                    "draws": mn},
        "verdict_scale": C.verdict_scale(sb),
        "verdict_peak": C.verdict_peak(plo, phi),
        "verdict_decay": C.verdict_decay(dlo, dhi, mlo, mhi)}
    print("real: conditional scale OR "
          f"{sb['conditional_scale_or']:.3f} "
          f"[{sb['conditional_scale_ci'][0]:.3f}, "
          f"{sb['conditional_scale_ci'][1]:.3f}] -> "
          f"{out['real']['verdict_scale']}")
    print(f"real: h1-h0 {pmed:+.3f} [{plo:+.3f}, {phi:+.3f}] -> "
          f"{out['real']['verdict_peak']}")
    print(f"real: h0-h4 balanced {dmed:+.3f} [{dlo:+.3f}, {dhi:+.3f}]; "
          f"mixed-balanced {mmed:+.3f} [{mlo:+.3f}, {mhi:+.3f}] -> "
          f"{out['real']['verdict_decay']}")
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=2, default=str)
    print("wrote", OUT)


if __name__ == "__main__":
    mp.set_start_method("fork")
    main()
