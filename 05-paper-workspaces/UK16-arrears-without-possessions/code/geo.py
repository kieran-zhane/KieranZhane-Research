"""UK16 shared local-authority code crosswalk.

One definition of the harmonised geography, imported by every UK16 script that
touches a local-authority code, so the MoJ panel, the census denominator and
every covariate are aggregated on exactly the same 318 authorities.

Target boundary set: England and Wales lower-tier authorities as they stand
after the 2023 local government reorganisation, with the 2025 Barnsley and
Sheffield re-codings folded back onto their legacy codes because both codes are
live within 2025 and the rows must be summed, not replaced.
"""

# 2023 local government reorganisation: successor -> predecessor districts.
LGR_2023 = {
    "E06000063": ["E07000026", "E07000028", "E07000029"],                # Cumberland
    "E06000064": ["E07000027", "E07000030", "E07000031"],                # Westmorland and Furness
    "E06000065": ["E07000163", "E07000164", "E07000165", "E07000166",
                  "E07000167", "E07000168", "E07000169"],                # North Yorkshire
    "E06000066": ["E07000187", "E07000188", "E07000189", "E07000246"],   # Somerset
}
LGR_NAMES = {"E06000063": "Cumberland",
             "E06000064": "Westmorland and Furness",
             "E06000065": "North Yorkshire",
             "E06000066": "Somerset"}

# 2025 re-coding: successor code -> legacy code. Both live within 2025.
RECODE_2025 = {"E08000038": "E08000016",     # Barnsley
               "E08000039": "E08000019"}     # Sheffield
RECODE_NAMES = {"E08000038": "Barnsley", "E08000039": "Sheffield"}

# Earlier reorganisations, superseded code -> current code.
LEGACY_TO_CURRENT = {
    # 2019 Dorset
    "E06000028": "E06000058", "E06000029": "E06000058",
    "E07000048": "E06000058",
    "E07000049": "E06000059", "E07000050": "E06000059",
    "E07000051": "E06000059", "E07000052": "E06000059",
    "E07000053": "E06000059",
    # 2019 Suffolk
    "E07000205": "E07000244", "E07000206": "E07000244",
    "E07000201": "E07000245", "E07000204": "E07000245",
    # 2019 Somerset West and Taunton, then 2023 Somerset
    "E07000190": "E06000066", "E07000191": "E06000066",
    "E07000246": "E06000066",
    # 2020 Buckinghamshire
    "E07000004": "E06000060", "E07000005": "E06000060",
    "E07000006": "E06000060", "E07000007": "E06000060",
    # 2021 Northamptonshire
    "E07000150": "E06000061", "E07000152": "E06000061",
    "E07000153": "E06000061", "E07000156": "E06000061",
    "E07000151": "E06000062", "E07000154": "E06000062",
    "E07000155": "E06000062",
}
for _succ, _preds in LGR_2023.items():
    for _pc in _preds:
        LEGACY_TO_CURRENT[_pc] = _succ

EW_PREFIXES = {"E06", "E07", "E08", "E09", "W06"}
NOT_IDENTIFIED = "1000"


def harmonise(code):
    """Map any historic England and Wales LA code onto the UK16 target set."""
    c = str(code)
    c = RECODE_2025.get(c, c)
    return LEGACY_TO_CURRENT.get(c, c)


def harmonise_series(s):
    return s.astype(str).map(harmonise)
