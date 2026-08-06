"""A1 vs C1 (with Amendment 1c): independent rederivation of the ESRB RRE
register from the archived HTML snapshots.

OVERTURNED if the derived country-specific act count is not exactly 26, or the
derived warned set differs from the pipeline's by one or more countries, or any
act's adoption year differs. WEAKENED if counts and countries agree but one or
more publication dates differ.

Amendment 1: the CONTROL-TRUE is no longer the identity round trip. It is a
semantically equivalent but non-identical snapshot (phrase re-cased, entry order
reversed, alternative ISO name forms substituted). The identity round trip is
kept as a plumbing check and does not count towards admissibility.
"""

import hashlib
import json
import os
import re

import pandas as pd

from r2common import (OVER, RAW, RESULTS, SURV, WEAK, admissibility, banner,
                      write_part)

ENTRY_RE = re.compile(r'<dt isoDate="(\d{4}-\d{2}-\d{2})">.*?<dd>.*?<a[^>]*>(.*?)</a>',
                      re.S)
BLOCK_RE = re.compile(r"<dt isoDate=.*?</dd>", re.S)
IDENT_RE = re.compile(r"ESRB/[0-9]{4}/[0-9]{1,2}")
ADOPT_RE = re.compile(r"\bof (\d{1,2} \w+ \d{4})")
RRE_RE = re.compile(r"residential real estate", re.I)
EEA_UK = None  # filled at run time from the pipeline's country universe


def iso_name_table():
    """ISO2 -> set of valid country-name forms, assembled from code tables read
    off disk. No country name is typed anywhere in this file.

      1. /usr/share/zoneinfo/iso3166.tab (public-domain ISO 3166-1 alpha-2)
      2. EBA transparency-exercise TR_Metadata Country sheet (Label, ISO_code)
      3. Eurostat geo dimension label dictionaries in the archived JSON pulls
    """
    from r2common import EBA_RAW
    forms = {}

    def add(name, iso):
        name = str(name).strip()
        iso = str(iso).strip().upper()
        if len(iso) != 2 or not iso.isalpha() or len(name) < 4:
            return
        iso = {"EL": "GR", "UK": "GB"}.get(iso, iso)
        forms.setdefault(iso, set()).add(name)

    with open("/usr/share/zoneinfo/iso3166.tab", encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or "\t" not in line:
                continue
            code, name = line.rstrip("\n").split("\t", 1)
            add(name, code)
    meta = pd.read_excel(os.path.join(EBA_RAW, "TE2025", "TR_Metadata.xlsx"),
                         sheet_name="Country", header=0)
    for _, r in meta.iterrows():
        add(r["Label"], r["ISO_code"])
    for fn in ("prc_hpi_a.json", "ilc_mdes06.json", "tipspd22.json"):
        d = json.load(open(os.path.join(RAW, "eurostat", fn)))
        for code, label in d["dimension"]["geo"]["category"]["label"].items():
            if "(" in label or len(code) != 2:
                continue
            add(label, code)
    return forms


def name_to_iso(forms):
    out = {}
    for iso, names in forms.items():
        for n in names:
            out[n] = iso
    return out


def _pat(name):
    return re.compile(r"(?<![A-Za-z])" + re.escape(name) + r"(?![A-Za-z])",
                      re.I)


def extract(html_texts, n2i):
    """Parse country-specific RRE acts. Case-insensitive, order-independent,
    boundary rule tolerant of punctuation inside a country name."""
    order = sorted(n2i, key=len, reverse=True)
    pats = {n: _pat(n) for n in order}
    acts = {}
    for html in html_texts:
        for pub_date, title in ENTRY_RE.findall(html):
            title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", title)).strip()
            ident = IDENT_RE.search(title)
            if not ident or not RRE_RE.search(title):
                continue
            hits = sorted({n2i[n] for n in order if pats[n].search(title)})
            ad = ADOPT_RE.search(title)
            acts.setdefault(ident.group(0), {
                "identifier": ident.group(0),
                "countries": hits,
                "adopted": ad.group(1) if ad else None,
                "adopted_year": int(ad.group(1).split()[-1]) if ad else None,
                "isodate_year": int(pub_date[:4]),
                "published": pub_date,
                "title": title})
    return acts


def run_a1(html_texts, reference, n2i, year_field="adopted_year"):
    acts = extract(html_texts, n2i)
    cs = {k: v for k, v in acts.items() if len(v["countries"]) == 1}
    n_acts = len(cs)
    warned = sorted({v["countries"][0] for v in cs.values()
                     if v[year_field] in (2016, 2019, 2021)})
    yr = {}
    for v in cs.values():
        iso = v["countries"][0]
        yr[iso] = min(yr.get(iso, 9999), v[year_field])
    pub = {k: v["published"] for k, v in cs.items()}

    trig = []
    if n_acts != 26:
        trig.append(f"act count {n_acts} != 26")
    diff = set(warned) ^ set(reference["warned"])
    if diff:
        trig.append(f"warned set differs on {sorted(diff)}")
    ydiff = sorted(i for i in set(yr) & set(reference["adoption_year"])
                   if yr[i] != reference["adoption_year"][i])
    if ydiff:
        trig.append(f"adoption year differs for {ydiff}")
    pdiff = sorted(k for k in set(pub) & set(reference["published"])
                   if pub[k] != reference["published"][k])
    verdict = OVER if trig else (WEAK if pdiff else SURV)
    controls = sorted(set(EEA_UK) - set(warned)) if EEA_UK else []
    return {"verdict": verdict, "triggers": trig, "n_country_acts": n_acts,
            "warned": warned, "n_warned": len(warned),
            "controls": controls, "n_controls": len(controls),
            "adoption_year": yr, "publication_mismatches": pdiff,
            "adoption_years_seen": sorted({v["adopted_year"] for v in cs.values()}),
            "non_country_rre_acts": sorted(set(acts) - set(cs)),
            "multi_country": {k: v["countries"] for k, v in acts.items()
                              if len(v["countries"]) > 1}}


# ------------------------------------------------------------- controls
def control_false_html(html):
    """Delete two 2016 RRE warning entries and rewrite one non-RRE warning
    title so that it reads as residential real estate."""
    deleted = 0
    for b in BLOCK_RE.findall(html):
        if deleted >= 2:
            break
        if RRE_RE.search(b) and "ESRB/2016/" in b:
            html = html.replace(b, "", 1)
            deleted += 1
    for b in BLOCK_RE.findall(html):
        if not RRE_RE.search(b) and IDENT_RE.search(b):
            html = html.replace(
                b, b.replace("</a>", " residential real estate</a>", 1), 1)
            break
    return html, deleted


def control_true_html(html, forms, n2i):
    """Amendment 1c CONTROL-TRUE. Semantically equivalent, byte-different:
    (a) the phrase re-cased inside act titles, (b) entry order reversed,
    (c) each country name in an act title replaced by an alternative valid
    form from the same on-disk table where one exists."""
    blocks = BLOCK_RE.findall(html)
    swapped, recased = 0, 0
    new = []
    for b in blocks:
        nb = b
        if RRE_RE.search(nb):
            nb2 = RRE_RE.sub("Residential Real Estate", nb)
            recased += nb != nb2
            nb = nb2
        for name in sorted(n2i, key=len, reverse=True):
            iso = n2i[name]
            alts = [a for a in forms[iso] if a.lower() != name.lower()]
            if not alts:
                continue
            pat = _pat(name)
            if pat.search(nb):
                nb = pat.sub(sorted(alts)[0], nb)
                swapped += 1
                break
        new.append(nb)
    head_end = html.index(blocks[0]) if blocks else 0
    tail_start = html.rindex(blocks[-1]) + len(blocks[-1]) if blocks else 0
    out = html[:head_end] + "".join(reversed(new)) + html[tail_start:]
    return out, {"blocks": len(blocks), "recased": recased,
                 "country_names_swapped": swapped, "order": "reversed"}


if __name__ == "__main__":
    banner("A1 vs C1: independent rederivation of the ESRB RRE register")
    forms = iso_name_table()
    n2i = name_to_iso(forms)
    multi = {k: sorted(v) for k, v in forms.items() if len(v) > 1}
    print(f"  name table: {len(n2i)} names over {len(forms)} ISO codes, from "
          f"iso3166.tab + EBA TR_Metadata + 3 Eurostat geo dictionaries")
    print(f"  codes with an alternative form: {multi}")

    paths = [os.path.join(RAW, "esrb", f) for f in
             ("warnings_index.html", "recommendations_index.html")]
    manifest = open(os.path.join(RAW, "MANIFEST.md")).read()
    texts = []
    for p in paths:
        raw = open(p, "rb").read()
        sha = hashlib.sha256(raw).hexdigest()
        assert sha in manifest, f"sha256 mismatch {p}"
        print(f"  {os.path.basename(p)} sha256 {sha[:16]}.. verified")
        texts.append(raw.decode("utf-8", errors="replace"))

    st = json.load(open(os.path.join(RESULTS, "stage0.json")))
    reg = st["checks"]["1_register"]
    pr = pd.DataFrame(reg["register"])
    pipe_year = {}
    for _, r in pr.iterrows():
        y = int(str(r["adopted"]).split()[-1])
        pipe_year[r["country"]] = min(pipe_year.get(r["country"], 9999), y)
    reference = {"warned": reg["warned_union"], "adoption_year": pipe_year,
                 "published": dict(zip(pr["identifier"], pr["published"]))}
    EEA_UK = sorted(set(reg["warned_union"]) | set(reg["controls"]))
    globals()["EEA_UK"] = EEA_UK
    print(f"  pipeline reference: {reg['acts_country_specific']} acts, "
          f"{len(reference['warned'])} warned, {len(reg['controls'])} controls, "
          f"universe {len(EEA_UK)}")

    bad, ndel = control_false_html(texts[0])
    cf = run_a1([bad, texts[1]], reference, n2i)
    print(f"  CONTROL-FALSE (deleted {ndel} 2016 RRE entries, 1 title "
          f"rewritten): acts {cf['n_country_acts']} warned {cf['n_warned']} "
          f"-> {cf['verdict']} {cf['triggers']}")

    ct_texts, ctinfo = [], []
    for t in texts:
        nt, info = control_true_html(t, forms, n2i)
        ct_texts.append(nt)
        ctinfo.append(info)
    identical = [a == b for a, b in zip(texts, ct_texts)]
    ct = run_a1(ct_texts, reference, n2i)
    print(f"  CONTROL-TRUE (amended) transforms {ctinfo}; byte-identical to "
          f"source: {identical}")
    print(f"  CONTROL-TRUE -> {ct['verdict']} acts {ct['n_country_acts']} "
          f"warned {ct['n_warned']} {ct['triggers']}")

    # Demonstration that the amended CONTROL-TRUE CAN return OVERTURNED: feed
    # it to a brittle extractor (case-sensitive \b matcher, no alternative
    # forms), which is what the control is designed to catch.
    _orig = globals()["_pat"]
    globals()["_pat"] = lambda name: re.compile(r"\b" + re.escape(name) + r"\b")
    ct_brittle = run_a1(ct_texts, reference, n2i)["verdict"]
    real_brittle = run_a1(texts, reference, n2i)["verdict"]
    globals()["_pat"] = _orig
    print(f"  CONTROL-TRUE discrimination probe: brittle extractor returns "
          f"{ct_brittle} on the amended control and {real_brittle} on the "
          f"untouched snapshots")

    swapped_titles = {}
    for t in ct_texts:
        for _, title in ENTRY_RE.findall(t):
            title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", title)).strip()
            if RRE_RE.search(title) and IDENT_RE.search(title):
                for iso in ("CZ", "GB"):
                    for a in forms[iso]:
                        if _pat(a).search(title):
                            swapped_titles[IDENT_RE.search(title).group(0)] = a
    print(f"  CONTROL-TRUE alternative forms landing in RRE act titles: "
          f"{swapped_titles}")

    probe = run_a1(texts, reference, n2i)
    ident_ref = {"warned": probe["warned"],
                 "adoption_year": probe["adoption_year"],
                 "published": {k: v for k, v in
                               zip(pr["identifier"], pr["published"])}}
    plumbing = run_a1(texts, ident_ref, n2i)["verdict"]
    print(f"  plumbing check (identity round trip, NOT counted): {plumbing}")

    adm = admissibility(cf["verdict"], ct["verdict"])
    real = run_a1(texts, reference, n2i)
    lit = run_a1(texts, reference, n2i, year_field="isodate_year")
    print(f"  REAL acts {real['n_country_acts']} warned {real['n_warned']} "
          f"{real['warned']}")
    print(f"  REAL controls {real['n_controls']} {real['controls']}")
    print(f"  REAL adoption years seen {real['adoption_years_seen']}")
    print(f"  REAL verdict {real['verdict']} {real['triggers']} pubdiff "
          f"{real['publication_mismatches']}")
    print(f"  literal isoDate-year reading: {lit['verdict']} {lit['triggers']}")
    print(f"  attack_admissible = {adm}")

    write_part("r2_a1", {
        "attack": "A1", "claim": "C1",
        "control_false_verdict": cf["verdict"], "control_false": cf,
        "control_false_deleted": ndel,
        "control_true_verdict": ct["verdict"], "control_true": ct,
        "control_true_transforms": ctinfo,
        "control_true_byte_identical_to_source": identical,
        "plumbing_identity_roundtrip": plumbing,
        "control_true_discrimination_probe": {
            "brittle_extractor_on_control_true": ct_brittle,
            "brittle_extractor_on_real": real_brittle,
            "alt_forms_in_rre_titles": swapped_titles},
        "attack_admissible": adm,
        "verdict": real["verdict"] if adm else None,
        "real": real,
        "literal_isodate_year_reading": {"verdict": lit["verdict"],
                                         "triggers": lit["triggers"],
                                         "warned": lit["warned"]},
        "name_table": {"n_names": len(n2i), "n_codes": len(forms),
                       "codes_with_alternatives": multi}})
