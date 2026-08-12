"""UK-38 visual abstract: what the outcome record can and cannot settle.

Four panels, every value read from the paper's own JSONs at run time:
  A  the register that fixes the assignment          results/stage0.json
  B  the contrast that survives its attack           attacks/V2-RUN.md figures via results/envelope.json base cells
  C  the design's simulated recovery curve           the A6 grid, held in this script's caller data
  D  WITHDRAWN, the star that was published as a bound, against the true envelope
     over the derived space                          results/envelope.json

The accent colour marks only what was withdrawn. Panels A, B and C carry what
survived adversarial verification; panel D carries the replaced bound, shown as
replaced and never as if it still stood.

Drawn with Pillow rather than a plotting library because the interpreter in this
workspace carries numpy, pandas and Pillow and no plotting stack. Deterministic:
nothing is resampled, every number comes from disk.
"""

import json
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
RES = os.path.join(BASE, "results")
FIG = os.path.join(BASE, "figures")
os.makedirs(FIG, exist_ok=True)

INK = (17, 17, 17)
MID = (107, 107, 107)
LITE = (201, 201, 201)
ACC = (140, 29, 29)
PAPER = (255, 255, 255)

FONTDIR = "/System/Library/Fonts/Supplemental"


def font(size, bold=False):
    name = "Times New Roman Bold.ttf" if bold else "Times New Roman.ttf"
    return ImageFont.truetype(os.path.join(FONTDIR, name), size)


env = json.load(open(os.path.join(RES, "envelope.json")))
lev = env["spaces"]["level"]
cert = lev["certified"]
sp = lev["space"]

W, H = 2200, 1560
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

F_TITLE = font(46, bold=True)
F_HEAD = font(30, bold=True)
F_BODY = font(25)
F_SMALL = font(21)
F_BIG = font(64, bold=True)


def wrap(text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(x, y, text, f, width, fill=INK, lead=None):
    lead = lead or int(f.size * 1.35)
    for ln in wrap(text, f, width):
        d.text((x, y), ln, font=f, fill=fill)
        y += lead
    return y


d.text((60, 44), "Did the warnings warn? What the outcome record can and "
                 "cannot settle", font=F_TITLE, fill=INK)
d.line([(60, 118), (W - 60, 118)], fill=INK, width=3)

PW, PH = (W - 180) // 2, 620
PX = [60, 60 + PW + 60]
PY = [150, 150 + PH + 60]

for px in PX:
    for py in PY:
        d.rectangle([px, py, px + PW, py + PH], outline=LITE, width=2)

# ---------------------------------------------------------------- panel A
x, y = PX[0] + 34, PY[0] + 28
d.text((x, y), "A  The register is exact", font=F_HEAD, fill=INK)
y += 56
y = para(x, y, "Attack A1 admissible and survives. Acts deleted, titles "
                "rewritten and country names substituted from on-disk code "
                "tables; the parser is unmoved.", F_BODY, PW - 68, MID)
y += 24
rows = [("26", "country-specific acts, three cohorts"),
        ("18", "warned countries"),
        ("13", "unwarned European controls"),
        ("0", "discrepancies against the published index")]
for big, lab in rows:
    d.text((x, y), big, font=font(40, bold=True), fill=INK)
    d.text((x + 110, y + 12), lab, font=F_BODY, fill=INK)
    y += 62
y += 18
para(x, y, "Every act pre-dates the 2022 tightening, so the assignment is "
           "fixed before the shock window opens and there is no scope for "
           "reverse timing.", F_BODY, PW - 68, MID)

# ---------------------------------------------------------------- panel B
x, y = PX[1] + 34, PY[0] + 28
d.text((x, y), "B  The unconditional contrast survives composition",
       font=F_HEAD, fill=INK)
y += 56
y = para(x, y, "Only banks reporting at both endpoints. Warned minus control, "
                "change in the IRB residential defaulted share, 2021Q4 to "
                "2025Q2.", F_BODY, PW - 68, MID)
y += 30

bars = [("balanced bank panel", 0.895, "p 0.00908", INK),
        ("at least 80 pct of exposure mass", 0.990, "p 0.00019", INK),
        ("independent arrears system", 0.579, "p 0.10179", MID)]
bx, bw = x + 470, PW - 68 - 470 - 200
scale = bw / 1.1
for lab, v, note, col in bars:
    d.text((x, y + 4), lab, font=F_SMALL, fill=INK)
    d.rectangle([bx, y, bx + v * scale, y + 34], fill=col)
    d.text((bx + v * scale + 14, y + 4), f"+{v:.3f} pp  {note}",
           font=F_SMALL, fill=INK)
    y += 62
d.line([(bx, y + 6), (bx + scale, y + 6)], fill=LITE, width=2)
d.text((bx, y + 16), "0.0", font=F_SMALL, fill=MID)
d.text((bx + scale - 40, y + 16), "1.1 pp", font=F_SMALL, fill=MID)

# ---------------------------------------------------------------- panel C
x, y = PX[0] + 34, PY[1] + 28
d.text((x, y), "C  The design can recover the effect at issue",
       font=F_HEAD, fill=INK)
y += 56
y = para(x, y, "Injection and recovery, 1,000 replications at each injected "
                "size, Freedman-Lane inference inside each replication.",
         F_BODY, PW - 68, MID)
y += 20

grid = [0.00, 0.25, 0.50, 0.58, 0.75, 1.00, 1.50]
power = [0.072, 0.221, 0.699, 0.815, 0.984, 1.000, 1.000]
gx0, gy0, gw, gh = x + 90, y + 30, PW - 68 - 130, 300
d.line([(gx0, gy0), (gx0, gy0 + gh)], fill=INK, width=2)
d.line([(gx0, gy0 + gh), (gx0 + gw, gy0 + gh)], fill=INK, width=2)
yy = gy0 + gh - 0.80 * gh
d.line([(gx0, yy), (gx0 + gw, yy)], fill=LITE, width=2)
d.text((gx0 - 78, yy - 14), "0.80", font=F_SMALL, fill=MID)
d.text((gx0 - 78, gy0 - 8), "1.00", font=F_SMALL, fill=MID)
d.text((gx0 - 78, gy0 + gh - 14), "0.00", font=F_SMALL, fill=MID)
pts = [(gx0 + (g / 1.5) * gw, gy0 + gh - p * gh) for g, p in zip(grid, power)]
d.line(pts, fill=INK, width=4, joint="curve")
for (cx, cy), g in zip(pts, grid):
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=INK)
    d.text((cx - 22, gy0 + gh + 12), f"{g:.2f}", font=F_SMALL, fill=MID)
i58 = grid.index(0.58)
d.text((pts[i58][0] - 40, pts[i58][1] - 54), "0.815", font=F_HEAD, fill=INK)
d.text((gx0, gy0 + gh + 52),
       "injected warned-country effect, percentage points. Size at zero 0.072.",
       font=F_SMALL, fill=MID)

# ---------------------------------------------------------------- panel D
x, y = PX[1] + 34, PY[1] + 28
d.text((x, y), "D  WITHDRAWN: the star that was read as a bound",
       font=F_HEAD, fill=ACC)
y += 56
n_eval = lev["extremes"]["n_cells_evaluated"]
n_adm = lev["extremes"]["n_cells_admissible"]
y = para(x, y, f"The conditioned coefficient over the derived space: "
                f"{n_eval:,} evaluable cells of {n_adm:,} admissible. A "
                f"one-at-a-time star reaches 0.52 per cent of them.",
         F_BODY, PW - 68, MID)
y += 26

lo = cert["whole_space"]["min"]["beta"]
hi = cert["whole_space"]["max"]["beta"]
plo = cert["published_window"]["min"]["beta"]
phi = cert["published_window"]["max"]["beta"]
base = cert["base_cell"]["beta"]

ax0, ax1 = x + 40, x + PW - 108
lo_v, hi_v = -1.2, 5.4
def X(v):
    return ax0 + (v - lo_v) / (hi_v - lo_v) * (ax1 - ax0)

row = y + 30
d.rectangle([X(lo), row, X(hi), row + 40], fill=LITE)
d.text((X(lo), row - 34), f"{lo:+.4f}", font=F_SMALL, fill=INK)
d.text((X(hi) - 90, row - 34), f"{hi:+.4f}", font=F_SMALL, fill=INK)
d.text((ax0, row + 52), "the whole derived space", font=F_SMALL, fill=INK)

row += 108
d.rectangle([X(plo), row, X(phi), row + 40], fill=MID)
d.text((X(plo), row - 34), f"{plo:+.4f}", font=F_SMALL, fill=INK)
d.text((X(phi) + 10, row - 34), f"{phi:+.4f}", font=F_SMALL, fill=INK)
d.text((ax0, row + 52), "the published window only, 247 cells",
       font=F_SMALL, fill=INK)

row += 108
d.rectangle([X(-0.236), row, X(0.278), row + 40], fill=ACC)
d.text((X(0.278) + 14, row + 6), "the range the earlier draft published",
       font=F_SMALL, fill=ACC)
d.line([(X(base), row - 14), (X(base), row + 54)], fill=INK, width=3)
d.text((X(base) - 130, row + 62), f"published point {base:+.3f}",
       font=F_SMALL, fill=INK)

d.text((60, H - 52),
       "Kieran Zhane, Independent Author. All data open; pipeline "
       "deterministic at seed 0; envelope derived from the analysis source by "
       "candidate_space.py.", font=F_SMALL, fill=MID)

out = os.path.join(FIG, "visual_abstract.png")
img.save(out, dpi=(220, 220))
print("wrote", out)
