"""UK-8 envelope check, part 3: what resolution does the published chart
actually carry?

Measures, in the NATIVE embedded raster of Chart 4.4 (the only encoding of
the sectoral values the Bank publishes), the pixel positions of the bar
tops for each scenario colour, the gridline spacing, and therefore the
pixel size of the adjacent-value differences each arm's ranking rests on.
Also checks whether any numeric bar labels exist in the page text layer.

Run with the workspace .venv (pypdfium2), as v2_chart_classes.py does.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from v2_chart_classes import (  # noqa: E402
    _page, embedded_raster, _colour_mask, BAR_COLOURS, SECTOR_ORDER)


def bar_tops(img, rgb, extents):
    """Top row (smallest row index) of the bar of one scenario colour
    inside each of the seven bar-group column extents, native pixels.
    Restricting to the recovered group extents excludes the legend
    swatches, which carry the same colours higher on the canvas."""
    mask = _colour_mask(img, rgb)
    mask[:150, :] = False   # legend swatches sit above the plot band
    tops, bottoms = [], []
    for lo, hi in extents:
        sub = mask[:, lo:hi + 1]
        colcount = sub.sum(axis=0)
        cols = np.where(colcount > 3)[0]
        assert len(cols) > 0, f"no {rgb} bar inside columns {lo}-{hi}"
        rows = np.where(sub[:, cols].any(axis=1))[0]
        tops.append(int(rows.min()))
        bottoms.append(int(rows.max()))
    return np.array(tops), np.array(bottoms)


def main():
    pdf = _page()
    img = embedded_raster(pdf)
    h, w = img.shape[:2]
    print(f"native embedded raster: {w} x {h} px")

    with open(os.path.join(HERE, "..", "..", "data", "processed",
                           "v2_chart44_classes.json")) as fh:
        extents = json.load(fh)["bar_group_extents"]

    out = {"raster_wh": [int(w), int(h)]}
    tops = {}
    base_rows = []
    for name, rgb in BAR_COLOURS.items():
        t, b = bar_tops(img, rgb, extents)
        tops[name] = t
        base_rows.append(b.max())
        print(f"\n{name}: bar tops (px rows) {t.tolist()}")
    base = int(np.median(base_rows))
    print(f"\ncommon baseline row (bar bottoms): ~{base}")

    # px per pp from the digitised values themselves: regress digitised pp
    # on (base - top) across all 21 bars
    import csv
    vals = {}
    with open(os.path.join(HERE, "..", "..", "data", "processed",
                           "cbes_chart44_sectoral.csv")) as fh:
        for row in csv.DictReader(fh):
            vals[row["cbes_sector"]] = (float(row["early_action_pp"]),
                                        float(row["late_action_pp"]),
                                        float(row["no_additional_action_pp"]))
    arms = ["early_action", "late_action", "no_additional_action"]
    xs, ys = [], []
    for ai, arm in enumerate(arms):
        for si, sec in enumerate(SECTOR_ORDER):
            xs.append(vals[sec][ai])
            ys.append(base - tops[arm][si])
    slope, icpt = np.polyfit(xs, ys, 1)
    print(f"\nnative px per pp (fit over 21 bars): {slope:.3f} "
          f"(intercept {icpt:.2f} px)")
    out["native_px_per_pp"] = round(float(slope), 3)

    # the pairs each arm's ranking rests on
    pairs = {
        "no_additional_action": [("Manufacturing (food)",
                                  "Manufacturing (coke and petrol)"),
                                 ("Manufacturing (other)",
                                  "Petrol and gas extraction, mining and "
                                  "quarrying")],
        "early_action": [("Crop and animal production",
                          "Forestry and fishing"),
                         ("Petrol and gas extraction, mining and quarrying",
                          "Manufacturing (other)")],
        "late_action": [("Crop and animal production",
                         "Forestry and fishing")],
    }
    out["pairs"] = {}
    for arm, plist in pairs.items():
        ai = arms.index(arm)
        for hi, lo in plist:
            i, j = SECTOR_ORDER.index(hi), SECTOR_ORDER.index(lo)
            dpx = int(tops[arm][j] - tops[arm][i])
            dpp = vals[hi][ai] - vals[lo][ai]
            print(f"{arm}: {hi.split('(')[-1].rstrip(')')} vs "
                  f"{lo.split('(')[-1].rstrip(')')}: digitised gap "
                  f"{dpp:+.2f} pp = {dpx} native px (bar tops rows "
                  f"{tops[arm][i]} vs {tops[arm][j]})")
            out["pairs"][f"{arm}:{hi}|{lo}"] = {
                "gap_pp": round(float(dpp), 2), "gap_native_px": dpx}

    # numeric labels on the page text layer?
    page = pdf[42]
    tp = page.get_textpage()
    text = tp.get_text_bounded()
    digit_tokens = [t for t in text.split() if
                    any(ch.isdigit() for ch in t)]
    print(f"\npage-43 text layer digit tokens: {digit_tokens}")
    out["page43_digit_tokens"] = digit_tokens
    bar_value_labels = [t for t in digit_tokens if t.replace(".", "", 1)
                        .isdigit() and float(t.replace("%", "")) > 4
                        and "%" not in t]
    print("tokens that could be bar value labels (>4, no %):",
          bar_value_labels)

    with open(os.path.join(HERE, "_raster_resolution_out.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("\nwritten: _raster_resolution_out.json")


if __name__ == "__main__":
    main()
