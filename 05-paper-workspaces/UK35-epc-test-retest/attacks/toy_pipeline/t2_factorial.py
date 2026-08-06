#!/usr/bin/env python3
"""Frozen toy pipeline, script 2 of 3. CONTROL-TRUE for A5 (Amendment 1).

Parsed, never executed. The two loops below give the enumerator the toy
characteristics dimension (three values) and the toy reweighting dimension
(two values).
"""


def factorial(mask):
    rows = []
    for ch_name, ch in (("toy_char_none", 0),
                        ("toy_char_strict", 1),
                        ("toy_char_tolerant", 2)):
        for rw_name, rw in (("toy_unweighted", 0),
                            ("toy_reweight_band", 1)):
            rows.append((ch_name, rw_name, mask))
    return rows
