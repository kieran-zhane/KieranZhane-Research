"""Injected cut, CONTROL-FALSE for A5. The enumerator is not told about
this file; it must find the window by parsing it."""


def injected(g):
    return (g >= 1) & (g <= 1480)
