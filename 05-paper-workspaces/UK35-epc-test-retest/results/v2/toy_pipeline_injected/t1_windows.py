#!/usr/bin/env python3
"""Frozen toy pipeline, script 1 of 3. CONTROL-TRUE for A5 (Amendment 1).

Not executed by the attack. Its only role is to be PARSED: the interval windows
below are written as literal bounded comparisons of the kind the real pipeline
uses, so the ast enumerator must find exactly {(1,90), (1,365), (1,730)}.
"""
import numpy as np


def windows(g):
    a = (g >= 1) & (g <= 730)
    b = (g >= 1) & (g <= 365)
    c = (g >= 1) & (g <= 90)
    return np.array([a, b, c])
