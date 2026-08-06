#!/usr/bin/env python3
"""Supplementary diagnostic, not a registered attack: is the orders-census recall
shortfall found by A-3 concentrated in the inherited shared panel
(_shared-infrastructure/.../gazette_events_sample.parquet, which supplies the 2022
to 2024 portion of orders_census) or in this workspace's own 2025-2026 pull?"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

import v2lib as V

WINDOWS = [("2022-07", "2023-05"), ("2023-07", "2024-05"),
           ("2024-07", "2025-05"), ("2025-07", "2026-05")]


def main():
    orders = pd.read_parquet(V.PROC / "orders_census.parquet")
    off = pd.read_parquet(V.PROC / "official_compulsory.parquet")
    onums = set(orders.company_number.dropna())
    out = {}
    for a, b in WINDOWS:
        sub = off[(off.month_registered >= a) & (off.month_registered <= b)]
        r = float(np.mean([n in onums for n in sub.company_number]))
        out[f"{a}..{b}"] = {"n": int(len(sub)), "order_recall": round(r, 4)}
        print(f"{a}..{b}  n={len(sub):5d}  order recall {r:.4f}")

    shared = pd.read_parquet(
        V.SHARED / "data" / "processed" / "gazette_events_sample.parquet")
    out["shared_panel"] = {"rows": int(len(shared)), "columns": list(shared.columns)}
    print("shared panel rows", len(shared))
    (V.SCRATCH / "a3b.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
