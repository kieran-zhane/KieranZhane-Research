"""UK-8 v2 / attack A2 support: recover the printed risk-channel classes of
CBES Chart 4.4 programmatically from the embedded raster.

A2 requires the class partition to be ENUMERATED FROM THE RASTER, not from a
written list, so this script recovers from pixels alone:
  1. the seven bar groups (three scenario bars each) and their column extents;
  2. the dashed vertical rules, found only in the gaps between bar groups;
  3. the induced partition of the seven sectors.
It also pulls the text of page 43 so the printed class headers are on record.

Writes data/processed/v2_chart44_classes.json.
Run with the workspace's own pinned interpreter (.venv/bin/python): pypdfium2
is not present in the shared venv.
"""
import json
import os
import re

import numpy as np
import pypdfium2 as pdfium

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(ROOT, "data", "raw")
PROC = os.path.join(ROOT, "data", "processed")

BAR_COLOURS = {"early_action": (60, 215, 217),
               "late_action": (255, 115, 0),
               "no_additional_action": (157, 112, 254)}

# left-to-right order of the seven bar groups, exactly as
# code/02_clean.py::CBES_SECTOR_ORDER records it.
SECTOR_ORDER = [
    "Manufacturing (coke and petrol)",
    "Gas, steam, electricity and AC supply",
    "Petrol and gas extraction, mining and quarrying",
    "Manufacturing (other)",
    "Manufacturing (food)",
    "Crop and animal production",
    "Forestry and fishing",
]


def _page():
    return pdfium.PdfDocument(os.path.join(RAW, "boe_cbes_2021_results_may2022.pdf"))


def embedded_raster(pdf):
    best = None
    for obj in pdf[42].get_objects():
        try:
            bm = obj.get_bitmap(render=False)
        except Exception:
            continue
        arr = bm.to_numpy()
        if arr.ndim == 2:
            arr = np.dstack([arr] * 3)
        arr = arr[:, :, :3].astype(int)
        if str(getattr(bm, "mode", "")).upper().startswith("BGR"):
            arr = arr[:, :, ::-1]          # pdfium hands back BGR
        if best is None or arr.size > best.size:
            best = arr
    if best is None:
        raise RuntimeError("no embedded raster found on page 43")
    return best


def _colour_mask(img, rgb):
    r, g, b = rgb
    return ((np.abs(img[:, :, 0] - r) < 40)
            & (np.abs(img[:, :, 1] - g) < 40)
            & (np.abs(img[:, :, 2] - b) < 40))


def _longest_run(col):
    """(length, bottom_row) of the longest contiguous True run in a column."""
    best, blen, cur, start = (0, -1), 0, 0, -1
    for i, v in enumerate(col):
        if v:
            if cur == 0:
                start = i
            cur += 1
            if cur > blen:
                blen, best = cur, (cur, i)
        else:
            cur = 0
    return best


def bar_mask(img):
    """Colour pixels belonging to plotted BARS, not to legend swatches.

    A bar is a long contiguous vertical run of a scenario colour standing on
    the chart's common baseline; a legend swatch is short and sits elsewhere.
    Both the run-length floor and the baseline are derived from the raster.
    """
    raw = np.zeros(img.shape[:2], bool)
    for rgb in BAR_COLOURS.values():
        raw |= _colour_mask(img, rgb)
    bottoms = []
    for c in range(img.shape[1]):
        ln, bot = _longest_run(raw[:, c])
        if ln >= 20:
            bottoms.append(bot)
    if not bottoms:
        raise RuntimeError("no bar-like colour runs found")
    baseline = int(np.bincount(np.array(bottoms)).argmax())
    m = np.zeros(img.shape[:2], bool)
    for c in range(img.shape[1]):
        ln, bot = _longest_run(raw[:, c])
        if ln >= 20 and abs(bot - baseline) <= 3:
            m[:, c] = raw[:, c]
    return m, baseline


def _runs(cols, gap):
    runs, cur = [], [int(cols[0])]
    for x in cols[1:]:
        if x - cur[-1] <= gap:
            cur.append(int(x))
        else:
            runs.append(cur)
            cur = [int(x)]
    runs.append(cur)
    return runs


def bar_groups(img, mask):
    """The seven sector bar groups, as (first_col, last_col) column extents.

    A sector's three scenario bars sit within a few pixels of one another;
    consecutive sectors are separated by a much wider gap. Group with a
    threshold well inside that separation, then keep the seven widest runs
    (the legend swatches and axis text at the left are narrower).
    """
    per_colour_runs = []
    for rgb in BAR_COLOURS.values():
        cm = _colour_mask(img, rgb) & mask
        cols = np.where(cm.sum(axis=0) > 2)[0]
        per_colour_runs.append(_runs(cols, 3))
    cols = np.where(mask.sum(axis=0) > 2)[0]
    runs = _runs(cols, 20)
    # a real sector group contains one bar of each of the three colours
    keep = []
    for rr in runs:
        lo, hi = rr[0], rr[-1]
        hits = sum(1 for cruns in per_colour_runs
                   if any(lo <= int(np.mean(c)) <= hi for c in cruns))
        if hits == 3 and (hi - lo) >= 30:
            keep.append((lo, hi))
    return keep


def dashed_rules(img, mask, groups):
    """Dashed vertical rules, searched only in the gaps between bar groups."""
    grey = img.mean(axis=2)
    bg = float(np.median(grey))
    bright = (grey > bg + 18) & ~mask
    rows = np.where(mask.any(axis=1))[0]
    band = bright[rows.min():rows.max() + 1]
    cnt = band.sum(axis=0)
    trans = np.abs(np.diff(band.astype(int), axis=0)).sum(axis=0)

    gaps = [(groups[i][1] + 4, groups[i + 1][0] - 4) for i in range(len(groups) - 1)]
    found = []
    for (lo, hi) in gaps:
        seg = np.arange(lo, hi + 1)
        if len(seg) < 8:
            continue
        med_cnt = float(np.median(cnt[seg]))
        cand = [c for c in seg
                if trans[c] >= 20 and cnt[c] >= max(3.0 * med_cnt, 40)]
        if not cand:
            continue
        for rr in _runs(np.array(cand), 3):
            found.append(float(np.mean(rr)))
    return found, bg


def page_text(pdf):
    tp = pdf[42].get_textpage()
    return tp.get_text_range()


def main():
    pdf = _page()
    img = embedded_raster(pdf)
    mask, baseline = bar_mask(img)
    groups = bar_groups(img, mask)
    assert len(groups) == 7, f"expected 7 bar groups, got {len(groups)}: {groups}"
    centres = [round((lo + hi) / 2, 1) for lo, hi in groups]

    rules, bg = dashed_rules(img, mask, groups)
    cls = [int(sum(1 for r in rules if r < c)) for c in centres]

    txt = page_text(pdf)
    flat = re.sub(r"\s+", " ", txt)
    headers = [h for h in ["Transition-vulnerable",
                           "Transition and physical risk-vulnerable",
                           "Physical risk-vulnerable"] if h in flat]

    partition = {}
    for sec, k in zip(SECTOR_ORDER, cls):
        partition.setdefault(str(k), []).append(sec)

    out = {
        "raster_shape_hw": [int(img.shape[0]), int(img.shape[1])],
        "bar_group_extents": [[int(a), int(b)] for a, b in groups],
        "bar_group_centres": centres,
        "divider_columns": [round(r, 1) for r in rules],
        "class_index_by_bar": cls,
        "sector_order": SECTOR_ORDER,
        "partition": partition,
        "printed_class_headers_found_on_page": headers,
        "footnote_year0_text_present": ("minus year 0" in flat)
                                       or ("minus year 0 impairment rate" in flat),
    }
    with open(os.path.join(PROC, "v2_chart44_classes.json"), "w") as fh:
        json.dump(out, fh, indent=2)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
