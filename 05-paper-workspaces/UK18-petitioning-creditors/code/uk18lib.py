#!/usr/bin/env python3
"""UK18 (CR-3) shared library: extractors, classifier, census-observable strata,
and the survey estimators used by 10-13.

Everything here is deterministic. SEED=0 is fixed by the callers.

Three layers of measurement are kept strictly apart, because the whole G2
argument turns on which layer a number comes from:

  L1 CENSUS      24,688 winding-up petition notices 2022-01-01..2026-07-19, feed
                 level only. The Atom feed truncates notice content at 201
                 characters, before the petitioner's name, so the petitioner is
                 NOT observable at this layer. What IS observable for every
                 notice is the court heading, which identifies the notice
                 template family (see census_template).
  L2 SAMPLE      385 per-notice full texts (SEED=0 stratified: 60 x 2450 for each
                 of 2022-2026, 30 x 2450 for each of 2016 and 2019, 25 x 2461).
                 The petitioner's name and creditor type live only here.
  L3 ESTIMATOR   L2 rates carried onto L1 counts by design weights.

The parsers are lifted unchanged from 00_stage0.py (v2 only; v1 is retained for
the coverage attack). Reproduced rather than imported because the Stage-0 module
name starts with a digit and is not importable.
"""
from __future__ import annotations

import re

import numpy as np

SEED = 0

# ------------------------------------------------------------------ extractors
COMPANY_NO_RE_V1 = re.compile(
    r"(?:Company\s+Number|Registered\s+(?:No|Number))[:.\s]+\(?([A-Z]{0,2}\s?\d{5,8})\)?",
    re.IGNORECASE,
)
CO_KEYWORD_V2 = re.compile(
    r"(?:Company\s+Number|Registered\s+(?:No|Number)|Registration\s+Number)"
    r"[:.\s]*\(?\s*([A-Z]{0,2}\s?\d{5,8})\s*\)?",
    re.IGNORECASE,
)
PAREN_NUM = re.compile(r"\(\s*((?:SC|NI|OC|SO|NC|FC|NF|NL|NP)?\s?\d{6,8})\s*\)", re.IGNORECASE)
WINDUP_ANCHOR = re.compile(r"wind\s+up|winding\s+up|in\s+the\s+matter\s+of", re.IGNORECASE)

PETITIONER_RES_V1 = [
    re.compile(
        r"presented(?:\s+to\s+the\s+Court)?\s+on\s+(?:the\s+)?[0-9A-Za-z ,]{4,40}?\s+"
        r"[Bb]y\s+(?:the\s+)?(.{2,220}?)(?=,?\s+(?:of|at|whose|care\s+of|c/o)\s)"
    ),
    re.compile(r"[Bb]y\s+(?:the\s+)?(.{2,220}?),?\s+claiming\s+to\s+be\s"),
]

TERMS_V2 = (
    r"(?:(?<!behalf)(?<!Behalf),?\s+(?:of|at|whose)\s"
    r"|,?\s+(?i:care\s+of)\s|,?\s+c/o\s"
    r"|,?\s+[Cc]laiming\s+to\s+be"
    r"|\s+craving\b|,?\s+having\s+its\s+registered"
    r"|,?\s+a\s+company\s+incorporated|,?\s+the\s+directors?\b"
    r"|\s+as\s+the\s+sole\s+director|\s+for\s+an\s+order\s+to\s+wind"
    r"|\s+(?i:acting\s+through)|\s+(?i:for\s+)?inter\s+alia\b"
    r"|,?\s+[Rr]egistered\s+(?:no|number|office)"
    r"|\s*\(\s*(?:[Rr]egistered|[Cc]ompany|CRN)"
    r"|,?\s+[Tt]rading\s+[Aa]s\b|\s+[Ww]ill\s+be\s+heard|\s+in\s+respect\s+of"
    r"|\s+[Pp]resented\b|\.\s)"
)
_DATEISH = r"[0-9A-Za-z ,.:]{4,45}?"
PETITIONER_RES_V2 = [
    re.compile(
        r"[Pp]resented(?:\s+to\s+the\s+Court)?\s+on\s+(?:the\s+)?" + _DATEISH
        + r"\s+[Bb]y\s+(?:the\s+)?(.{2,220}?)(?=" + TERMS_V2 + ")"
    ),
    re.compile(
        r"[Pp]resented\s+to\s+[^,.]{3,120}?\s+[Bb]y\s+(?:the\s+)?(.{2,220}?)(?=" + TERMS_V2 + ")"
    ),
    re.compile(
        r"[Pp]resented\b[^.]{0,170}?\s[Bb]y\s+(?:the\s+)?(.{2,220}?)(?=" + TERMS_V2 + ")"
    ),
    re.compile(r"[Bb]y\s+(?:the\s+)?(.{2,220}?),?\s+[Cc]laiming\s+to\s+be\s"),
]
BAD_NAME = re.compile(r"^(?:order|virtue|reason|the\s+court|this\s+court|which)\b", re.IGNORECASE)
POSTCODE = re.compile(r",?\s+[A-Z]{1,2}\d{1,2}[A-Z]?\s*\d[A-Z]{2}\b")
TRAIL_PAREN = re.compile(
    r"\s*\((?:the\s*)?[\"“'].*?[\"”'].*?\)\s*$|\s*\(\s*CRN[^)]*\)\s*$", re.IGNORECASE)
STREETY = re.compile(
    r"\b(?:House|Street|Road|Lane|Avenue|Court|Close|Drive|Place|Square|Estate|"
    r"Industrial|Floor|Unit|Suite|PO\s+Box|Business\s+Centre|Way)\b"
)

TYPE_PATTERNS = [
    ("company_or_officeholder", re.compile(
        r"^Company\b|^the\s+Company\b|\bacting\s+by\b|\bsole\s+director\b|\bdirectors?\s+of\b|"
        r"\bthe\s+[Ss]upervisors?\b|\bjoint\s+administrators?\b|\bliquidators?\b", re.I)),
    ("hmrc", re.compile(
        r"HM\s*REVENUE|H\.?\s*M\.?\s*REVENUE|HIS\s+MAJESTY|HER\s+MAJESTY|"
        r"COMMISSIONERS\s+(?:FOR|OF)|INLAND\s+REVENUE|CUSTOMS\s+AND\s+EXCISE", re.I)),
    ("government_other", re.compile(
        r"SECRETARY\s+OF\s+STATE|FINANCIAL\s+CONDUCT\s+AUTHORITY|PENSIONS\s+REGULATOR|"
        r"ADVOCATE\s+GENERAL|DEPARTMENT\s+(?:OF|FOR)\b", re.I)),
    ("local_authority", re.compile(r"\bCOUNCIL\b|BOROUGH\s+OF|\bCITY\s+OF\b", re.I)),
    ("bank_or_lender", re.compile(
        r"\bBANKS?\b|HSBC|BARCLAYS|LLOYDS|NATWEST|NATIONAL\s+WESTMINSTER|SANTANDER|"
        r"CLYDESDALE|HANDELSBANKEN|CLOSE\s+BROTHERS|FUNDING\s+CIRCLE|IWOCA|ALLICA|"
        r"OAKNORTH|SHAWBROOK|ALDERMORE|PARAGON|METRO\s+BANK|STARLING|BIBBY|"
        r"ULTIMATE\s+FINANCE|INVESTEC|TRIPLE\s+POINT|LEUMI|ARBUTHNOT|CYNERGY|"
        r"RECOGNISE|LENDING|INVOICE\s+DISCOUNTING|FINANCE\s+(?:LTD|LIMITED|PLC|LLP)|"
        r"CAPITAL\s+(?:LTD|LIMITED|PLC)", re.I)),
]


def _norm_num(n: str) -> str:
    n = re.sub(r"\s+", "", n).upper()
    return n.zfill(8) if n.isdigit() else n


def extract_company_number_v1(text: str) -> str | None:
    m = COMPANY_NO_RE_V1.search(text or "")
    return _norm_num(m.group(1)) if m else None


def extract_company_number_v2(text: str, company_name=None) -> tuple[str | None, str | None]:
    t = re.sub(r"\s+", " ", text or "")
    m = CO_KEYWORD_V2.search(t)
    if m:
        return _norm_num(m.group(1)), "keyword"
    if isinstance(company_name, str):
        cn = re.sub(r"\s+", " ", company_name).strip()
        if cn:
            for mm in re.finditer(re.escape(cn), t, re.IGNORECASE):
                p = PAREN_NUM.search(t[mm.end():mm.end() + 60])
                if p:
                    return _norm_num(p.group(1)), "debtor_paren"
    a = WINDUP_ANCHOR.search(t)
    if a:
        p = PAREN_NUM.search(t[a.start():])
        if p:
            return _norm_num(p.group(1)), "windup_paren"
    return None, None


def extract_petitioner_v1(text: str) -> str | None:
    for rx in PETITIONER_RES_V1:
        m = rx.search(text or "")
        if m:
            name = re.sub(r"\s+", " ", m.group(1).strip(" ,.;"))
            if len(name) >= 3:
                return name
    return None


def _clean_name(n: str) -> str:
    n = re.sub(r"\s+", " ", n).strip(" ,.;:")
    n = TRAIL_PAREN.sub("", n)
    m = POSTCODE.search(n)
    if m:
        n = n[:m.start()]
    for mm in re.finditer(r",\s", n):
        if STREETY.search(n[mm.end():]) or re.match(r"\d", n[mm.end():]):
            n = n[:mm.start()]
            break
    return n.strip(" ,.;:")


def extract_petitioner_v2(text: str) -> tuple[str | None, str | None]:
    t = re.sub(r"\s+", " ", text or "")
    for i, rx in enumerate(PETITIONER_RES_V2):
        m = rx.search(t)
        if m:
            name = _clean_name(m.group(1))
            if len(name) >= 3 and not BAD_NAME.match(name):
                return name, f"rx{i + 1}"
    return None, None


def classify(name) -> str | None:
    if not isinstance(name, str):
        return None
    for label, rx in TYPE_PATTERNS:
        if rx.search(name):
            return label
    return "other_trade_landlord_individual"


# ----------------------------------------------- census-observable notice strata
# The court heading survives the feed's 201-character truncation for every notice
# in the census, and it identifies which filing route produced the notice. These
# labels are computed from the feed snippet ALONE, so the identical function
# applies to all 24,688 census rows and to the 300 sampled rows: post-stratifying
# on them is exact, not a model.
TEMPLATE_ORDER = [
    "ChD_CompaniesCourt", "BPC", "HCJ_other", "county_court", "district_registry",
    "scots_craving", "company_address_frag", "NI", "other",
]


def census_template(snippet) -> str:
    s = snippet if isinstance(snippet, str) else ""
    if re.search(r"\(Chancery Division\)\s*Companies Court", s, re.I):
        return "ChD_CompaniesCourt"
    if re.search(r"BUSINESS\s*(?:AND|&)\s*PROPERTY COURT", s, re.I):
        return "BPC"
    if re.search(r"County Court", s, re.I):
        return "county_court"
    if re.search(r"District Registry", s, re.I):
        return "district_registry"
    if re.search(r"Sheriff|Sheriffdom|Court of Session", s, re.I):
        return "scots_craving"
    if re.search(r"Northern Ireland", s, re.I):
        return "NI"
    if re.match(r"\s*Company Address", s):
        return "company_address_frag"
    if re.search(r"High Court of Justice", s, re.I):
        return "HCJ_other"
    return "other"


def census_jurisdiction(snippet, number) -> str:
    """Jurisdiction from the feed snippet alone (census-observable)."""
    s = snippet if isinstance(snippet, str) else ""
    n = number if isinstance(number, str) else ""
    if n.startswith("SC") or re.search(r"Sheriff|Sheriffdom|Court of Session", s, re.I):
        return "scotland"
    if n.startswith("NI") or re.search(r"Northern Ireland", s, re.I):
        return "northern_ireland"
    if re.match(r"\s*Company Address", s):
        # the Edinburgh/Belfast submission form puts Company Address first and the
        # court heading past the truncation point; resolved by number when present
        return "gazette_form_unknown"
    if n[:2].isdigit() or re.search(r"High Court of Justice|Companies Court|County Court", s, re.I):
        return "england_wales"
    return "unknown"


def norm_coname(s) -> str:
    s = re.sub(r"&amp;", "&", str(s)).upper()
    s = re.sub(r"\b(LIMITED|LTD|PLC|LLP|COMPANY|CO)\b", "", s)
    return re.sub(r"[^A-Z0-9]", "", s)


# ------------------------------------------------------------------- estimators
def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (max(0.0, c - h), min(1.0, c + h))


def strat_estimate(cells, z: float = 1.96):
    """Design-based estimate of a proportion from stratified sampling.

    cells: list of (N_h census size, k_h sample successes, n_h sample size).
    Strata with n_h == 0 contribute their weight with rate 0 and are reported
    separately by the caller as a Manski width.
    Returns (point, se, lo, hi, unlabelled_weight).
    """
    N = sum(c[0] for c in cells)
    point = 0.0
    var = 0.0
    unl = 0.0
    for N_h, k_h, n_h in cells:
        W = N_h / N
        if n_h == 0:
            unl += W
            continue
        p_h = k_h / n_h
        point += W * p_h
        fpc = max(0.0, 1.0 - n_h / N_h) if N_h > 1 else 0.0
        # small-sample-safe within-stratum variance (Agresti-Coull style floor)
        p_ac = (k_h + 2) / (n_h + 4)
        var += (W ** 2) * fpc * p_ac * (1 - p_ac) / n_h
    se = var ** 0.5
    return point, se, max(0.0, point - z * se), min(1.0, point + z * se), unl


def jeffreys_draws(k, n, size, rng):
    """Posterior draws for a binomial rate under the Jeffreys prior.

    Handles the degenerate strata (0 of 85, 125 of 125) that a plug-in binomial
    variance would report as exactly zero.
    """
    return rng.beta(k + 0.5, max(n - k, 0) + 0.5, size=size)


def poststrat_posterior(cells, draws: int = 20000, seed: int = SEED):
    """Monte-Carlo posterior for a post-stratified proportion.

    cells: list of (N_h, k_h, n_h). Unlabelled strata (n_h == 0) get the
    Jeffreys prior Beta(0.5, 0.5), i.e. maximum honest ignorance.
    Returns (mean, lo95, hi95, draws array).
    """
    rng = np.random.default_rng(seed)
    N = sum(c[0] for c in cells)
    acc = np.zeros(draws)
    for N_h, k_h, n_h in cells:
        acc += (N_h / N) * jeffreys_draws(k_h, n_h, draws, rng)
    return float(acc.mean()), float(np.quantile(acc, 0.025)), float(np.quantile(acc, 0.975)), acc


def manski_bounds(cells):
    """Worst-case bounds when unlabelled strata take rate 0 and rate 1."""
    N = sum(c[0] for c in cells)
    lo = hi = 0.0
    for N_h, k_h, n_h in cells:
        W = N_h / N
        if n_h == 0:
            hi += W
        else:
            lo += W * (k_h / n_h)
            hi += W * (k_h / n_h)
    return lo, hi


def two_prop_z(k1, n1, k2, n2):
    p1, p2 = k1 / n1, k2 / n2
    p = (k1 + k2) / (n1 + n2)
    se = (p * (1 - p) * (1 / n1 + 1 / n2)) ** 0.5
    if se == 0:
        return 0.0, 1.0
    z = (p2 - p1) / se
    from math import erfc
    return float(z), float(erfc(abs(z) / 2 ** 0.5))


def mde_two_prop(p_base, n1, n2, alpha=0.05, power=0.80):
    """Minimum detectable difference in proportions, two-sided, normal approx."""
    z_a, z_b = 1.959963985, 0.841621234
    var = p_base * (1 - p_base) * (1 / n1 + 1 / n2)
    return float((z_a + z_b) * var ** 0.5)
