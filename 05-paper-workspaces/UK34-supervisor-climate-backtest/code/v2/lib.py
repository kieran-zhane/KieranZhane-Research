"""UK-34 v2 shared library: two independent PDF text extractors, exact
Spearman criticals, paths. SEED = 0 everywhere sampling is used.

EXTRACTOR E1 ("fitz_blocks"): PyMuPDF page.get_text("text"), the library's own
block/line assembly. Normalisation N1: collapse all whitespace to single
spaces, keep case.

EXTRACTOR E2 ("char_geom"): rebuilt from page.get_text("rawdict") CHARACTER
boxes with an assembly written here: characters are banded into lines by the
y-centre of their own bbox, sorted by x, and a space is inserted whenever the
horizontal gap exceeds 0.30 of the running median character width. Normalisation
N2: NFKD unicode fold, dash/quote/ligature mapping to ASCII, casefold, collapse
whitespace. E2 shares only the glyph-to-unicode layer with E1 (no second PDF
library is installed and no installs are permitted); the line assembly, the
space insertion and the normalisation are independent.
"""

import itertools
import os
import re
import unicodedata

import numpy as np

SEED = 0
WS = ("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
      "Portfolio/Summer 2026 Research/05-paper-workspaces")
UK34 = os.path.join(WS, "UK34-supervisor-climate-backtest")
RAW = os.path.join(UK34, "data", "raw")
PROC = os.path.join(UK34, "data", "processed")
RESULTS = os.path.join(UK34, "results")
V2 = os.path.join(UK34, "code", "v2")
SCRATCH = os.path.join(V2, "_scratch")

PDFS = {
    "CBES": "boe_cbes_2021_results_may2022.pdf",
    "ECB": "ecb_2022_cst_report.pdf",
    "FED": "fed_pilot_csa_summary_2024.pdf",
    "BOC_OSFI": "boc_osfi_pilot_final_2022.pdf",
    "APRA": "apra_cva_results_2022.pdf",
    "ACPR": "acpr_pilot_results_2021.pdf",
}
FIVE = ["CBES", "ECB", "FED", "BOC_OSFI", "APRA"]


# --------------------------------------------------------------- extractors
def norm1(s):
    return re.sub(r"\s+", " ", s).strip()


_MAP = {"‐": "-", "‑": "-", "‒": "-", "–": "-",
        "—": "-", "―": "-", "−": "-", "‘": "'",
        "’": "'", "“": '"', "”": '"', "ﬁ": "fi",
        "ﬂ": "fl", " ": " "}


def norm2(s):
    s = "".join(_MAP.get(ch, ch) for ch in s)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", s).strip().casefold()


def extract_E1(path):
    """-> list of page strings, normalisation N1."""
    import fitz
    doc = fitz.open(path)
    out = [norm1(p.get_text("text")) for p in doc]
    doc.close()
    return out


def extract_E2(path):
    """-> list of page strings, independent char-geometry assembly + N2."""
    return [norm2(" ".join(ls)) for ls in extract_E2_lines(path)]


def extract_E2_lines(path):
    """-> list of pages, each a list of geometrically reconstructed lines."""
    import fitz
    doc = fitz.open(path)
    pages = []
    for page in doc:
        chars = []
        rd = page.get_text("rawdict")
        for blk in rd.get("blocks", []):
            for ln in blk.get("lines", []):
                for sp in ln.get("spans", []):
                    for ch in sp.get("chars", []):
                        x0, y0, x1, y1 = ch["bbox"]
                        chars.append((0.5 * (y0 + y1), x0, x1, ch["c"]))
        if not chars:
            pages.append([])
            continue
        widths = [c[2] - c[1] for c in chars if c[2] > c[1]]
        med_w = float(np.median(widths)) if widths else 1.0
        chars.sort(key=lambda c: (c[0], c[1]))
        lines, cur, cy = [], [], chars[0][0]
        for c in chars:
            if abs(c[0] - cy) > 0.45 * med_w * 2.0:
                lines.append(cur)
                cur, cy = [], c[0]
            cur.append(c)
        lines.append(cur)
        buf = []
        for ln in lines:
            ln.sort(key=lambda c: c[1])
            prev_x1 = None
            txt = []
            for _, x0, x1, ch in ln:
                if prev_x1 is not None and (x0 - prev_x1) > 0.30 * med_w:
                    txt.append(" ")
                txt.append(ch)
                prev_x1 = x1
            buf.append("".join(txt))
        pages.append(buf)
    doc.close()
    return pages


def anchor_confirmed(anchor, e2_pages):
    """Is `anchor` present in the E2 text of any page (N2 normalisation)?"""
    a = norm2(anchor)
    return any(a in p for p in e2_pages)


# --------------------------------------------- exact Spearman null / critical
_CRIT_CACHE = {}


def spearman_null(n):
    """Exact |rho| null (n <= 10, full enumeration) or 1e6 seeded permutations."""
    if n in _CRIT_CACHE:
        return _CRIT_CACHE[n]
    base = np.arange(n, dtype=np.int64)
    denom = n * (n * n - 1)
    if n <= 10:
        chunks = []
        it = itertools.permutations(range(n))
        while True:
            blk = list(itertools.islice(it, 200000))
            if not blk:
                break
            arr = np.asarray(blk, dtype=np.int64)
            d = arr - base
            chunks.append(1.0 - 6.0 * (d * d).sum(axis=1) / denom)
        rhos = np.concatenate(chunks)
        exact = True
    else:
        rng = np.random.default_rng(SEED)
        rhos = np.empty(1_000_000)
        for i in range(0, 1_000_000, 100000):
            arr = np.argsort(rng.random((100000, n)), axis=1)
            d = arr - base
            rhos[i:i + 100000] = 1.0 - 6.0 * (d * d).sum(axis=1) / denom
        exact = False
    a = np.abs(rhos)
    support = np.unique(a)
    tail = np.array([(a >= c).mean() for c in support])
    ok = support[tail <= 0.05]
    crit = float(ok.min()) if len(ok) else float(support.max())
    _CRIT_CACHE[n] = (rhos, crit, exact)
    return _CRIT_CACHE[n]


def spearman_rho(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    rx = _rank(x)
    ry = _rank(y)
    rx = rx - rx.mean()
    ry = ry - ry.mean()
    den = np.sqrt((rx * rx).sum() * (ry * ry).sum())
    return float((rx * ry).sum() / den) if den > 0 else 0.0


def _rank(a):
    order = np.argsort(a, kind="mergesort")
    r = np.empty(len(a), dtype=float)
    r[order] = np.arange(1, len(a) + 1, dtype=float)
    # average ties
    vals, inv, cnt = np.unique(a, return_inverse=True, return_counts=True)
    if (cnt > 1).any():
        sums = np.zeros(len(vals))
        np.add.at(sums, inv, r)
        r = (sums / cnt)[inv]
    return r


def exact_p(rho_obs, rhos):
    return float((np.abs(rhos) >= abs(rho_obs) - 1e-12).mean())
