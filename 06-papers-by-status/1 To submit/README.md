# 1. To submit

Four papers, each cleared by the mechanical submission gate at
`05-paper-workspaces/_shared-tools/submission_gate.py`, which exits non-zero on any
failure and whose own mutation suite catches 10 of 10 injected defects.

| Paper | Journal | Gate |
|---|---|---|
| UK-37 | Statistical Journal of the IAOS | v2 certified end to end |
| UK-1a | Data and Policy | 24 findings to 0, 8 of 8 checks |
| UK-2 | Energy Policy | 53 findings to 0, 8 of 8 checks |
| UK-11 | Ecological Economics | 74 findings to 0, 8 of 8 checks |

UK-1a, UK-2 and UK-11 each took five repair passes. The first four were hand-listed and
each closed several defects while introducing two or three more. The fifth ran against a
written-down gate and closed 151 findings between them without leaking new ones, which
is the difference between checking by eye and checking by script.

WHAT THE GATE DOES NOT CHECK, and these are the things a human still has to do before
the portal. It cannot see a withdrawn claim restated in different words, because the
sweep is literal-string. It does not judge whether an asserted word cap is correct, only
that a source exists for it. It does not decide whether the derived specification space
is complete, which is candidate_space.py's job and is the assumption the envelope
findings rest on. It does not check that every referee point was answered responsively.
And it does not cover journal-specific formatting: line numbering, anonymisation,
title-page separation, figure resolution, declarations, ORCID, CRediT. The full list of
twelve prints at the foot of every run.

Two items on UK-37 are still open and are not gate failures: four publisher sources are
named in text without citation markers, and nine references carry no observed DOI.
