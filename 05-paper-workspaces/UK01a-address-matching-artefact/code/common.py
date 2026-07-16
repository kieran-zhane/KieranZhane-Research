#!/usr/bin/env python3
"""Shared helpers for the UK-1 pipeline: paths, postcode/address normalisation.

Imported by 01_parse_epc.py, 02_match.py, 03_analysis.py, 04_figures.py.
Nothing here reads or writes data; it is pure functions plus path constants,
so that the normalisation rule the paper reports is defined in exactly one
place and every stage uses the identical rule.
"""
from __future__ import annotations

import re
from pathlib import Path

# ---------------------------------------------------------------- paths
ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
FIGS = ROOT / "figures"

PORTFOLIO = ROOT.parents[1]
EPC_RAW = PORTFOLIO / "02-datasets" / "data" / "raw" / "epc-non-domestic-csv"
SHARED = ROOT.parent / "_shared-infrastructure"
SHARED_PROC = SHARED / "data" / "processed"
CH_BASIC_ZIP = SHARED / "data" / "raw" / "BasicCompanyDataAsOneFile-2026-07-01.zip"

# Version of the postcode/address normalisation rules below. Cached derived
# artefacts record it and are rebuilt when it changes, so that editing a rule
# can never leave a stale cache silently feeding the reported match rates.
RULE_VERSION = "2026-07-16.4-ch-admin-sic-codes"

# ---------------------------------------------------------------- postcode
# BS7666-style UK postcode. Applied after stripping all whitespace.
_PC_RE = re.compile(r"^([A-Z]{1,2}\d[A-Z\d]?)(\d[A-Z]{2})$")


def norm_postcode(pc: object) -> str | None:
    """Canonical 'OUTWARD INWARD' postcode, or None if not a valid UK postcode.

    Rule: uppercase, remove every space, require the BS7666 pattern, then
    re-insert the single space before the final three characters. Values that
    do not match the pattern are returned as None and counted as 'no usable
    postcode' rather than silently passed through.
    """
    if pc is None:
        return None
    s = str(pc).strip().upper().replace(" ", "").replace(" ", "")
    if not s or s in {"NAN", "NONE", "NULL"}:
        return None
    m = _PC_RE.match(s)
    if not m:
        return None
    return f"{m.group(1)} {m.group(2)}"


def postcode_sector(pc: object) -> str | None:
    """'LS2 9' from 'LS2 9HZ' (outward + first inward digit)."""
    p = norm_postcode(pc)
    return None if p is None else p[: p.index(" ") + 2]


# ---------------------------------------------------------------- address
_PUNCT_RE = re.compile(r"[^A-Z0-9 ]+")
_WS_RE = re.compile(r"\s+")

# Deliberately conservative: only unambiguous thoroughfare/unit abbreviations.
# Expanding this list widens matching but raises the false-positive rate; the
# rule is fixed here so the reported match rates are reproducible.
_ABBREV = {
    "STREET": "ST",
    "ROAD": "RD",
    "AVENUE": "AVE",
    "DRIVE": "DR",
    "LANE": "LN",
    "COURT": "CT",
    "PLACE": "PL",
    "SQUARE": "SQ",
    "CRESCENT": "CRES",
    "TERRACE": "TER",
    "GARDENS": "GDNS",
    "BUILDINGS": "BLDGS",
    "BUILDING": "BLDG",
    "SAINT": "ST",
    "UNITS": "UNIT",
    "FLOORS": "FLOOR",
    "NORTH": "N",
    "SOUTH": "S",
    "EAST": "E",
    "WEST": "W",
}

# Tokens that carry no premises-identifying information.
_STOP = {"THE", "OF", "AND", "AT", "TO", "LTD", "LIMITED"}


def norm_address(*parts: object) -> str:
    """Normalise one or more address lines into a single comparable string.

    Rule: join the non-empty parts with a space, uppercase, '&' -> 'AND',
    strip every character that is not A-Z/0-9/space, collapse whitespace,
    expand the conservative abbreviation map, drop stop tokens.
    """
    raw = " ".join(str(p) for p in parts if p is not None and str(p).strip() and str(p).strip().lower() != "nan")
    s = raw.upper().replace("&", " AND ")
    s = _PUNCT_RE.sub(" ", s)
    s = _WS_RE.sub(" ", s).strip()
    if not s:
        return ""
    toks = [_ABBREV.get(t, t) for t in s.split(" ")]
    toks = [t for t in toks if t not in _STOP]
    return " ".join(toks)


def address_tokens(norm: str) -> frozenset[str]:
    """Token set of a normalised address (for token-overlap matching)."""
    return frozenset(norm.split(" ")) if norm else frozenset()


_NUM_RE = re.compile(r"^(\d+)([A-Z]?)$")

# Words whose FOLLOWING number identifies a sub-building unit, not a street
# number. 'FLOOR' is deliberately excluded: it is preceded by its ordinal
# ('1ST FLOOR 3 HOLYWELL HILL'), so the number after it is the street number.
_UNIT_PREFIX = {
    "UNIT", "FLAT", "SUITE", "BLOCK", "ROOM", "APARTMENT", "APT", "STUDIO",
    "KIOSK", "BAY", "PLOT", "STALL", "SHOP", "STORE", "PITCH", "BOOTH",
}


def _scan_numbers(norm: str) -> tuple[str | None, str | None]:
    """Split a normalised address's numbers into (street_number, unit_number).

    Scans left to right. A number directly after a unit-prefix word is a unit
    identifier, and so is a number immediately following it (address ranges are
    written as bare adjacent numbers, e.g. 'UNIT 15 16 ORBITAL PARK'). The
    first number not consumed as a unit identifier is the street number.

      '9 PRINCES SQ'                       -> ('9',  None)
      '1ST FLOOR 3 HOLYWELL HILL'          -> ('3',  None)
      'UNIT 3 FLOYDS CORNER THE PARADE'    -> (None, '3')
      'UNIT 15 16 N ORBITAL COMMERCIAL PARK'-> (None, '15')
      'SUITE 3 2ND FLOOR TRIDENT HOUSE 42 48 VICTORIA ST' -> ('42', '3')
      'YPP HOUSE'                          -> (None, None)
    """
    if not norm:
        return None, None
    toks = norm.split(" ")
    unit: str | None = None
    i = 0
    n = len(toks)
    while i < n:
        m = _NUM_RE.match(toks[i])
        if not m:
            i += 1
            continue
        num = m.group(1) + m.group(2)
        if i > 0 and toks[i - 1] in _UNIT_PREFIX:
            # unit identifier; also swallow a bare range partner ('15 16')
            if unit is None:
                unit = num
            i += 1
            while i < n and _NUM_RE.match(toks[i]):
                i += 1
            continue
        return num, unit
    return None, unit


def primary_number(norm: str) -> str | None:
    """Street-level building number of a normalised address, or None.

    None means the premises carries no street number (name-only, or a
    sub-unit identified only within a building). Such premises cannot be
    matched by the number tier; they are counted, not silently dropped.
    """
    return _scan_numbers(norm)[0]


def unit_number(norm: str) -> str | None:
    """Sub-building unit identifier ('UNIT 3' -> '3'), or None."""
    return _scan_numbers(norm)[1]


# ---------------------------------------------------------------- floor
# Non-domestic EPCs are frequently lodged per FLOOR of a building, and
# registered offices frequently name a floor too. When both name a floor and
# the floors differ, the certificate and the company describe different space
# in the same building. Detecting this is what makes that measurable.
_ORDINAL_WORD = {
    "GROUND": "0", "GND": "0", "BASEMENT": "-1", "LOWERGROUND": "-0.5",
    "FIRST": "1", "SECOND": "2", "THIRD": "3", "FOURTH": "4", "FIFTH": "5",
    "SIXTH": "6", "SEVENTH": "7", "EIGHTH": "8", "NINTH": "9", "TENTH": "10",
    "ELEVENTH": "11", "TWELFTH": "12", "MEZZANINE": "M", "TOP": "TOP",
}
_ORDINAL_NUM = re.compile(r"^(\d+)(ST|ND|RD|TH)$")
_FLOOR_TOK = {"FLOOR", "FLR", "FLOORS"}


def _as_floor_level(tok: str) -> str | None:
    if tok in _ORDINAL_WORD:
        return _ORDINAL_WORD[tok]
    m = _ORDINAL_NUM.match(tok)
    return m.group(1) if m else None


def floor_level(norm: str) -> str | None:
    """Canonical floor level named in an address, or None if none is named.

    'THIRD FLOOR 167 169 GREAT PORTLAND ST'        -> '3'
    '167 169 GREAT PORTLAND ST 5TH FLOOR'          -> '5'
    'GND FLR S E 1ST FLR S 27 OLD GLOUCESTER ST'   -> '0'   (first named floor)
    '128 CITY RD'                                  -> None
    """
    if not norm:
        return None
    toks = norm.split(" ")
    for i, t in enumerate(toks):
        if t in _FLOOR_TOK:
            if i > 0:
                lv = _as_floor_level(toks[i - 1])
                if lv is not None:
                    return lv
            if i + 1 < len(toks):
                lv = _as_floor_level(toks[i + 1])
                if lv is not None:
                    return lv
    # 'BASEMENT 63 66 HATTON GARDEN' - the word alone implies the level
    for t in toks:
        if t in {"BASEMENT", "MEZZANINE"}:
            return _ORDINAL_WORD[t]
    return None


# 'C/O' written INTO the address text. The structured RegAddress.CareOf field
# is populated for well under 1% of companies, so this is the agent signal that
# actually carries information. norm_address turns 'C/O' into 'C O'.
_CO_RE = re.compile(r"(^|\s)C O(\s|$)")


def has_care_of_text(norm: str) -> bool:
    """True if the normalised address text itself contains a 'C/O' marker."""
    return bool(norm) and bool(_CO_RE.search(norm))


# ---------------------------------------------------------------- SIC
# SIC 2007 section letters from the 5-digit code's division (first 2 digits).
_SECTION_BOUNDS = [
    ("A", 1, 3), ("B", 5, 9), ("C", 10, 33), ("D", 35, 35), ("E", 36, 39),
    ("F", 41, 43), ("G", 45, 47), ("H", 49, 53), ("I", 55, 56), ("J", 58, 63),
    ("K", 64, 66), ("L", 68, 68), ("M", 69, 75), ("N", 77, 82), ("O", 84, 84),
    ("P", 85, 85), ("Q", 86, 88), ("R", 90, 93), ("S", 94, 96), ("T", 97, 98),
    ("U", 99, 99),
]

SECTION_LABEL = {
    "DORMANT": "Dormant company (CH code 99999)",
    "RES_PM": "Residents property management (CH code 98000)",
    "NONTRADE": "Non-trading company (CH code 74990)",
    "A": "Agriculture, forestry & fishing",
    "B": "Mining & quarrying",
    "C": "Manufacturing",
    "D": "Electricity & gas supply",
    "E": "Water & waste",
    "F": "Construction",
    "G": "Wholesale & retail trade",
    "H": "Transport & storage",
    "I": "Accommodation & food service",
    "J": "Information & communication",
    "K": "Finance & insurance",
    "L": "Real estate",
    "M": "Professional, scientific & technical",
    "N": "Administrative & support service",
    "O": "Public administration & defence",
    "P": "Education",
    "Q": "Health & social work",
    "R": "Arts, entertainment & recreation",
    "S": "Other service activities",
    "T": "Household employers",
    "U": "Extraterritorial organisations",
}


# Companies House administrative codes that are NOT ordinary SIC 2007 activity
# codes. Mapping them by division is actively misleading, so each becomes its
# own category:
#   99999 'Dormant Company'          -> division 99 -> section U
#        would label 38k+ dormant shells 'Extraterritorial organisations'
#        (real extraterritorial bodies, code 99000, number only ~248).
#   98000 'Residents property management' -> division 98 -> section T
#        would label ~59k flat-management companies 'Household employers'.
#   74990 'Non-trading company'      -> division 74 -> section M
#        would label non-trading shells 'Professional, scientific & technical'.
CH_ADMIN_SIC = {
    "99999": "DORMANT",
    "98000": "RES_PM",
    "74990": "NONTRADE",
}
NON_TRADING_CATEGORIES = {"DORMANT", "NONTRADE"}


def sic_section(code: object) -> str | None:
    """SIC 2007 section letter, or a Companies House administrative category.

    Returns 'DORMANT'/'RES_PM'/'NONTRADE' for the CH placeholder codes above
    (see CH_ADMIN_SIC) rather than forcing them into a section letter they do
    not belong to. Returns None when no code is supplied.
    """
    if code is None:
        return None
    s = str(code).strip()
    if not s.isdigit():
        return None
    if s in CH_ADMIN_SIC:
        return CH_ADMIN_SIC[s]
    div = int(s[:2])
    for letter, lo, hi in _SECTION_BOUNDS:
        if lo <= div <= hi:
            return letter
    return None


# EPC asset rating bands, best to worst. 'A+' is a distinct band in the
# non-domestic register (net exporter of energy) and is kept separate.
BANDS = ["A+", "A", "B", "C", "D", "E", "F", "G"]

# Colour-blind-safe qualitative palette (Okabe-Ito), used by 04_figures.py.
OKABE_ITO = {
    "black": "#000000",
    "orange": "#E69F00",
    "sky": "#56B4E9",
    "green": "#009E73",
    "yellow": "#F0E442",
    "blue": "#0072B2",
    "vermillion": "#D55E00",
    "purple": "#CC79A7",
    "grey": "#999999",
}
