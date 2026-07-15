#!/usr/bin/env python3
"""05_palette_check.py — computable colour-vision-deficiency check for the figure palettes.

Simulates protanopia and deuteranopia with the Machado, Oliveira & Fernandes
(2009) severity-1.0 matrices (doi:10.1109/TVCG.2009.113), converts to CIE Lab
(D65) and reports the minimum pairwise deltaE (Euclidean Lab distance) per
figure colour set. Target: >= 12 under every simulation (secondary encodings —
line styles / direct labels — are used in the figures regardless).

The numbers quoted in RESULTS.md section 6 are produced by running this script.
"""
import numpy as np

# Machado et al. (2009), severity 1.0, applied in linear RGB
PROT = np.array([[0.152286, 1.052583, -0.204868],
                 [0.114503, 0.786281, 0.099216],
                 [-0.003882, -0.048116, 1.051998]])
DEUT = np.array([[0.367322, 0.860646, -0.227968],
                 [0.280085, 0.672501, 0.047413],
                 [-0.011820, 0.042940, 0.968881]])

PALETTES = {
    "Figure 1 (bars grey; elec blue; gas vermillion)": ["#444444", "#0072B2", "#D55E00"],
    "Figure 1c fills (shortfall vermillion; surplus blue)": ["#D55E00", "#0072B2"],
    "Figure 2 cohorts (blue; green; vermillion)": ["#0072B2", "#009E73", "#D55E00"],
    "Figure 3 (fit purple; points grey)": ["#CC79A7", "#444444"],
    "all marks pooled": ["#444444", "#0072B2", "#D55E00", "#009E73", "#CC79A7"],
}


def hex2lin(h):
    v = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)


def lin2lab(rgb):
    M = np.array([[0.4124564, 0.3575761, 0.1804375],
                  [0.2126729, 0.7151522, 0.0721750],
                  [0.0193339, 0.1191920, 0.9503041]])
    xyz = M @ rgb / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])


def min_de(hexes, sim):
    labs = [lin2lab(np.clip(sim @ hex2lin(h), 0, 1)) for h in hexes]
    return min(np.linalg.norm(labs[i] - labs[j])
               for i in range(len(labs)) for j in range(i + 1, len(labs)))


if __name__ == "__main__":
    ok = True
    for name, hexes in PALETTES.items():
        vals = {s: min_de(hexes, m) for s, m in
                [("normal", np.eye(3)), ("protan", PROT), ("deutan", DEUT)]}
        worst = min(vals.values())
        flag = "PASS" if worst >= 12 else "FAIL"
        ok &= worst >= 12
        print(f"[{flag}] {name}: min deltaE normal={vals['normal']:.1f} "
              f"protan={vals['protan']:.1f} deutan={vals['deutan']:.1f}")
    raise SystemExit(0 if ok else 1)
