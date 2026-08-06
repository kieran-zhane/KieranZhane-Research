"""A8 vs C8: hindsight leakage in the conditioner vintage.

Registered escape, which binds before anything else: if fewer than 18 of the 24
estimation countries can be recovered for BOTH conditioners from the archived
2021-12-09 risk dashboard PDFs, the attack is NOT IMPLEMENTABLE and C8 is
DROPPED. No partial-coverage version is admissible.

OVERTURNED if the vintage-substituted S3 beta_warned exceeds +0.58 pp with
permutation p below 0.05, or if the vintage-to-current rank correlation falls
below 0.90 for either conditioner. WEAKENED if that rank correlation lies in
[0.90, 0.95], or the vintage-substituted beta lies in [0.30, 0.58] pp.

Amendment 1c replaces the CONTROL-TRUE identity substitution with a neutral
perturbation at rank correlation 0.97 and no warned-specific shift.
"""

import hashlib
import os
import re

import fitz
import numpy as np
from scipy import stats

from r2common import (OVER, RAW, SEED, SURV, WEAK, admissibility, banner,
                      fl_permutation_p, load_panel, modal, write_part)

PDFS = ["rd_20211209_annex2.pdf", "rd_20211209_dashboard.pdf"]
CONDS = {"d_hh_debt_15_21": re.compile(r"household debt", re.I),
         "boom_hpi_15_21": re.compile(r"(residential property price|house price)",
                                      re.I)}
S3 = ["boom_hpi_15_21", "d_hh_debt_15_21", "eba_t0_share_pct"]
Y = "d_share_pp"
ISO_RE = (r"(?<![A-Za-z])(AT|BE|BG|CY|CZ|DE|DK|EE|EL|ES|FI|FR|GB|GR|HR|HU|IE|"
          r"IS|IT|LT|LU|LV|MT|NL|NO|PL|PT|RO|SE|SI|SK|UK)(?![A-Za-z])")
NUM_RE = r"-?\d+(?:[.,]\d+)?"


def recover(paths, isos):
    """Attempt a country-level numeric recovery for each conditioner from the
    archived vintage PDFs: any page whose text matches the indicator caption on
    which an ISO code sits next to a number in the extracted text layer."""
    found = {k: {} for k in CONDS}
    pages = {k: [] for k in CONDS}
    for path in paths:
        doc = fitz.open(path)
        for pno in range(doc.page_count):
            text = doc[pno].get_text()
            for key, pat in CONDS.items():
                if not pat.search(text):
                    continue
                pages[key].append(f"{os.path.basename(path)}:{pno}")
                for a, b in re.findall(ISO_RE + r"[^A-Za-z0-9]{0,8}" + NUM_RE,
                                       text) or []:
                    pass
                for m in re.finditer(ISO_RE + r"[^A-Za-z0-9]{0,8}(" + NUM_RE
                                     + ")", text):
                    iso = {"EL": "GR", "UK": "GB"}.get(m.group(1), m.group(1))
                    if iso in isos:
                        found[key].setdefault(
                            iso, float(m.group(2).replace(",", ".")))
                for m in re.finditer("(" + NUM_RE + r")[^A-Za-z0-9]{0,8}"
                                     + ISO_RE, text):
                    iso = {"EL": "GR", "UK": "GB"}.get(m.group(2), m.group(2))
                    if iso in isos:
                        found[key].setdefault(
                            iso, float(m.group(1).replace(",", ".")))
    return found, pages


def run_a8(panel, vintage, n_perm=100000):
    """vintage: {conditioner: {iso: value}}. Substituted wherever supplied,
    current values retained elsewhere. Same code path for real and controls."""
    d = panel[panel[Y].notna()].copy()
    d["w"] = d["warned"].astype(float)
    rank_corr, revisions = {}, {}
    sub = d.copy()
    for col, vals in vintage.items():
        cur, vin = [], []
        for iso, v in vals.items():
            if iso in sub.index and np.isfinite(sub.loc[iso, col]):
                cur.append(float(sub.loc[iso, col]))
                vin.append(float(v))
                sub.loc[iso, col] = float(v)
        if len(cur) >= 3:
            rank_corr[col] = float(stats.spearmanr(cur, vin).statistic)
            a = np.abs(np.asarray(cur) - np.asarray(vin))
            revisions[col] = {"n": len(cur), "median_abs": float(np.median(a)),
                              "max_abs": float(a.max())}
        else:
            rank_corr[col] = float("nan")
            revisions[col] = {"n": len(cur)}
    dd = sub[[Y, "w"] + S3].dropna()
    b, se, _, p = fl_permutation_p(dd[Y].to_numpy(float),
                                   dd["w"].to_numpy(float),
                                   dd[S3].to_numpy(float), n_perm=n_perm)
    trig, weak = [], []
    if b > 0.58 and p < 0.05:
        trig.append(f"vintage-substituted beta {b:+.3f} p {p:.4f}")
    for col, rc in rank_corr.items():
        if not np.isfinite(rc) or rc < 0.90:
            trig.append(f"{col} vintage-to-current rank correlation {rc:.4f} "
                        "< 0.90")
        elif rc < 0.95:
            weak.append(f"{col} rank correlation {rc:.4f} in [0.90, 0.95]")
    if 0.30 <= b <= 0.58:
        weak.append(f"vintage-substituted beta {b:+.3f} in [0.30, 0.58]")
    verdict = OVER if trig else (WEAK if weak else SURV)
    return {"verdict": verdict, "triggers": trig, "weak_flags": weak,
            "n": int(len(dd)), "beta_warned": round(b, 4), "se": round(se, 4),
            "perm_p": round(p, 5), "rank_corr": {k: round(v, 4)
                                                 for k, v in rank_corr.items()},
            "revisions": revisions}


def pseudo_vintage(panel, cols, target_rho, seed, warned_shift=None):
    """Quantile-matched perturbation of the current values at a target
    vintage-to-current Spearman rank correlation, solved numerically."""
    rng = np.random.default_rng(seed)
    out = {}
    for col in cols:
        s = panel[col].dropna()
        v = s.to_numpy(float)
        order = np.sort(v)
        z = stats.norm.ppf((stats.rankdata(v) - 0.5) / len(v))
        e = rng.normal(0, 1, len(v))
        lo, hi = 0.0, 1.0
        for _ in range(60):
            r = (lo + hi) / 2
            mix = r * z + np.sqrt(max(1 - r * r, 0.0)) * e
            new = order[np.argsort(np.argsort(mix))]
            got = float(stats.spearmanr(v, new).statistic)
            if got < target_rho:
                lo = r
            else:
                hi = r
        out[col] = dict(zip(s.index, new))
    if warned_shift:
        for col, sh in warned_shift.items():
            if col in out:
                for iso in out[col]:
                    if bool(panel.loc[iso, "warned"]):
                        out[col][iso] = out[col][iso] + sh
    return out


if __name__ == "__main__":
    banner("A8 vs C8: as-of-adoption conditioner vintage")
    panel = load_panel()
    isos = sorted(panel.index[panel[Y].notna()])
    manifest = open(os.path.join(RAW, "MANIFEST.md")).read()
    paths = []
    for f in PDFS:
        p = os.path.join(RAW, "esrb", f)
        sha = hashlib.sha256(open(p, "rb").read()).hexdigest()
        assert sha in manifest, f"sha256 mismatch {f}"
        print(f"  {f} sha256 {sha[:16]}.. verified")
        paths.append(p)

    found, pages = recover(paths, set(isos))
    both = [i for i in isos if all(i in found[k] for k in CONDS)]
    for k in CONDS:
        print(f"  {k}: caption-matching pages {pages[k]}; countries with a "
              f"recovered value {len(found[k])}/{len(isos)} -> "
              f"{sorted(found[k])}")
    print(f"  recovered for BOTH conditioners: {len(both)}/{len(isos)} {both}")
    implementable = len(both) >= 18
    print(f"  registered escape threshold 18 of {len(isos)} -> implementable = "
          f"{implementable}")

    # Controls, run on the substitution machinery for the record.
    cf_vin = pseudo_vintage(panel, list(CONDS), 0.70, SEED,
                            warned_shift={"d_hh_debt_15_21": -8.0})
    cf = run_a8(panel, cf_vin)
    ct_v = [run_a8(panel, pseudo_vintage(panel, list(CONDS), 0.97, s),
                   n_perm=20000)["verdict"] for s in range(21)]
    ct = modal(ct_v)
    ct0 = run_a8(panel, pseudo_vintage(panel, list(CONDS), 0.97, SEED))
    print(f"  CONTROL-FALSE (rank corr 0.70, warned -8 pp on leverage): "
          f"{cf['verdict']} beta {cf['beta_warned']} p {cf['perm_p']} "
          f"rank_corr {cf['rank_corr']} triggers {cf['triggers']}")
    print(f"  CONTROL-TRUE (amended; rank corr 0.97, no warned shift) per-seed "
          f"{ct_v}")
    print(f"  CONTROL-TRUE modal {ct}; seed0 beta {ct0['beta_warned']} p "
          f"{ct0['perm_p']} rank_corr {ct0['rank_corr']} triggers "
          f"{ct0['triggers']} weak {ct0['weak_flags']}")
    adm = admissibility(cf["verdict"], ct)

    real = run_a8(panel, {k: found[k] for k in CONDS}) if implementable else None
    note = ("The 2021-12-09 dashboard prints country labels and axis tick "
            "labels in its text layer; the per-country values are drawn as "
            "vector bars and are not present as text. Annex II is a prose "
            "description of the indicators and carries no country values. "
            "Neither document publishes household debt to GDP or 2015-2021 "
            "residential property price growth as a country-level series: the "
            "nearest items are household debt to gross disposable income "
            "(chart 2.10), an aggregate debt-to-GDP stacked bar (chart 2.5) "
            "and over/undervaluation of residential property prices (chart "
            "3.12), all as charts without numeric text.")
    outcome = ("NOT IMPLEMENTABLE, C8 DROPPED" if not implementable
               else ("verdict recorded" if adm else "INADMISSIBLE"))
    print(f"  outcome: {outcome}")
    print(f"  attack_admissible = {adm and implementable}")
    write_part("r2_a8", {"attack": "A8", "claim": "C8",
                         "implementable": implementable,
                         "countries_recovered_both": len(both),
                         "countries_required": 18,
                         "n_estimation_countries": len(isos),
                         "recovered_counts": {k: len(v) for k, v in found.items()},
                         "recovered_values": found,
                         "caption_pages": pages,
                         "control_false_verdict": cf["verdict"],
                         "control_false": cf,
                         "control_true_verdict": ct, "control_true_seeds": ct_v,
                         "control_true_seed0": ct0,
                         "attack_admissible": bool(adm and implementable),
                         "verdict": (real["verdict"]
                                     if (implementable and adm) else None),
                         "real": real, "outcome": outcome, "note": note})
