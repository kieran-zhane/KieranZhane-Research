"""UK-8 envelope check: follow-up queries on the corrected grid.

Winning-cell detail (n, exact p), the adjudicator's continuity slice, the
n=7-only restriction, the corrected rates-only slice, within-class
distributions, and the corrected A1 aggregates for the record.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_common as vc  # noqa: E402


def show(row, tag):
    print(f"{tag}: rho {row.rho:+.4f}  n={row.n}  exact_p={row.exact_p:.4f}  "
          f"{row.count_def}|{row.margin}|{row.baseline}|"
          f"{row.win_start}-{row.win_end}|{row.weighting}|{row.denominator}|"
          f"{row.food}|{row.extraction}|{row.other_manuf}|{row.crop}")


def main():
    data = vc.load()
    part = data["classes"]["class_index_by_bar"]
    subsets = {
        "transition_union": [vc.SECTORS[k] for k in range(7)
                             if part[k] in (0, 1)],
        "physical": [vc.SECTORS[k] for k in range(7) if part[k] == 2],
    }
    grid, _ = vc.build_grid(data, verbose=False, subsets=subsets)

    la = grid[grid.arm == "late_action_pp"]
    show(la.loc[la.rho.idxmin()], "LA MIN")
    show(la.loc[la.rho.idxmax()], "LA MAX")

    LEV = ["flat2019", "seasonal2019", "avg2018_19", "avg2017_19"]
    sl = la[(la.baseline.isin(LEV)) & (la.margin == "all")
            & (la.weighting == "unweighted") & (la.denominator == "counts")]
    pos = sl[sl.rho > 0]
    print(f"\nadjudicator continuity slice n={len(sl)}: "
          f"[{sl.rho.min():+.4f}, {sl.rho.max():+.4f}], {len(pos)} positive, "
          f"broad among positives {(pos.count_def == 'broad').sum()}")

    n7 = la[la.n == 7]
    print(f"\nLA n=7 cells: {len(n7)}: [{n7.rho.min():+.4f}, "
          f"{n7.rho.max():+.4f}], median {n7.rho.median():+.4f}, "
          f"{(n7.rho > 0).sum()} positive ({(n7.rho > 0).mean():.1%})")
    show(n7.loc[n7.rho.idxmax()], "LA MAX n=7")
    show(n7.loc[n7.rho.idxmin()], "LA MIN n=7")

    rt = la[la.denominator == "rates_per_active_company"]
    print(f"\nLA rates cells (corrected): {len(rt)}: "
          f"[{rt.rho.min():+.4f}, {rt.rho.max():+.4f}], "
          f"median {rt.rho.median():+.4f}, share>0 {(rt.rho > 0).mean():.3f}")

    for c in ["rho_transition_union", "rho_physical"]:
        v = la[c].dropna()
        print(f"LA {c}: [{v.min():+.3f}, {v.max():+.3f}], "
              f"median {v.median():+.3f}, share>0 {(v > 0).mean():.3f}, "
              f"share==+1 {(v == 1).mean():.3f}")
    naa = grid[grid.arm == "no_additional_action_pp"]
    for c in ["rho_transition_union", "rho_physical"]:
        v = naa[c].dropna()
        print(f"NAA {c}: [{v.min():+.3f}, {v.max():+.3f}], "
              f"median {v.median():+.3f}, share>0 {(v > 0).mean():.3f}")

    for arm in vc.ARMS:
        h = vc.headline_row(grid, arm)
        print(f"headline {arm}: {float(h.rho.iloc[0]):+.4f}")
    print()
    for arm in vc.ARMS:
        g = grid[grid.arm == arm]
        print(f"corrected A1 aggregates {arm}: median {g.rho.median():+.4f}, "
              f"share>0 {(g.rho > 0).mean():.3f}, n {len(g)}")


if __name__ == "__main__":
    main()
