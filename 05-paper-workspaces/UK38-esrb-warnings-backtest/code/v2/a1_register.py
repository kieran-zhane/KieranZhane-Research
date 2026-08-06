"""A1 vs C1: rederive the ESRB RRE register from the archived HTML with a
country-name table read off disk rather than typed out.

OVERTURNED if the derived country-specific act count is not exactly 26, or the
derived warned set differs from the pipeline's by one or more countries, or any
act's adoption year differs. WEAKENED if counts and countries agree but one or
more publication dates differ.
"""

import hashlib
import json
import os
import re

import pandas as pd

from v2common import (BASE, EBA_RAW, OVER, RAW, RESULTS, SURV, WEAK,
                      admissibility, banner, write_part)

ENTRY_RE = re.compile(r'<dt isoDate="(\d{4}-\d{2}-\d{2})">.*?<dd>.*?<a[^>]*>(.*?)</a>',
                      re.S)
IDENT_RE = re.compile(r"ESRB/[0-9]{4}/[0-9]{1,2}")
ADOPT_RE = re.compile(r"of (\d{1,2} \w+ \d{4})")
RRE_RE = re.compile(r"residential real estate", re.I)


def iso_name_table():
    """Country-name -> ISO2, built from two code tables read off disk:
    the public-domain ISO 3166 alpha-2 table shipped with the tz database,
    and the EBA transparency-exercise Country dimension sheet (Label,
    ISO_code). No country name is typed in this file."""
    names = {}
    with open("/usr/share/zoneinfo/iso3166.tab", encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or "\t" not in line:
                continue
            code, name = line.rstrip("\n").split("\t", 1)
            names.setdefault(name.strip(), code.strip())
    meta = os.path.join(EBA_RAW, "TE2025", "TR_Metadata.xlsx")
    d = pd.read_excel(meta, sheet_name="Country", header=0)
    d.columns = [str(c) for c in d.columns]
    for _, r in d.iterrows():
        lab, iso = str(r["Label"]).strip(), str(r["ISO_code"]).strip()
        if len(iso) == 2 and iso.isalpha():
            names.setdefault(lab, iso.upper())
    return names


def extract(html_texts, names):
    """Parse acts out of the supplied HTML strings. Pure function."""
    order = sorted(names, key=len, reverse=True)
    pats = {n: re.compile(r"\b" + re.escape(n) + r"\b", re.I) for n in order}
    acts = {}
    for html in html_texts:
        for pub_date, title in ENTRY_RE.findall(html):
            title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", title)).strip()
            ident = IDENT_RE.search(title)
            if not ident or not RRE_RE.search(title):
                continue
            ident = ident.group(0)
            hits = sorted({names[n] for n in order if pats[n].search(title)})
            ad = ADOPT_RE.search(title)
            acts.setdefault(ident, {
                "identifier": ident,
                "countries": hits,
                "adopted": ad.group(1) if ad else None,
                "adopted_year": int(ad.group(1).split()[-1]) if ad else None,
                "published": pub_date,
                "title": title,
            })
    return acts


def run_a1(html_texts, reference, names):
    """reference: {'n_acts': int, 'warned': [...], 'adoption_year': {iso->yr},
    'published': {ident->date}} to compare against."""
    acts = extract(html_texts, names)
    country_acts = {k: v for k, v in acts.items() if len(v["countries"]) == 1}
    n_acts = len(country_acts)
    warned = sorted({v["countries"][0] for v in country_acts.values()
                     if v["adopted_year"] in (2016, 2019, 2021)})
    derived_year = {}
    for v in country_acts.values():
        iso = v["countries"][0]
        derived_year[iso] = min(derived_year.get(iso, 9999), v["adopted_year"])
    pub = {k: v["published"] for k, v in country_acts.items()}

    trig = []
    if n_acts != 26:
        trig.append(f"act count {n_acts} != 26")
    diff = set(warned) ^ set(reference["warned"])
    if diff:
        trig.append(f"warned set differs on {sorted(diff)}")
    yr_diff = [i for i in set(derived_year) & set(reference["adoption_year"])
               if derived_year[i] != reference["adoption_year"][i]]
    if yr_diff:
        trig.append(f"adoption year differs for {sorted(yr_diff)}")
    pub_diff = [k for k in set(pub) & set(reference["published"])
                if pub[k] != reference["published"][k]]
    verdict = OVER if trig else (WEAK if pub_diff else SURV)
    return {"verdict": verdict, "triggers": trig, "n_country_acts": n_acts,
            "warned": warned, "n_warned": len(warned),
            "adoption_year": derived_year, "published": pub,
            "publication_mismatches": sorted(pub_diff),
            "non_country_rre_acts": sorted(set(acts) - set(country_acts)),
            "multi_country_hits": {k: v["countries"] for k, v in acts.items()
                                   if len(v["countries"]) > 1}}


def corrupt(html):
    """CONTROL-FALSE: delete two 2016 RRE warning entries and rewrite one
    non-RRE warning title so that it reads as residential real estate."""
    blocks = re.findall(r"<dt isoDate=.*?</dd>", html, re.S)
    deleted = 0
    for b in blocks:
        if deleted >= 2:
            break
        if RRE_RE.search(b) and re.search(r"ESRB/2016/", b):
            html = html.replace(b, "", 1)
            deleted += 1
    for b in re.findall(r"<dt isoDate=.*?</dd>", html, re.S):
        if not RRE_RE.search(b) and IDENT_RE.search(b):
            html = html.replace(b, b.replace("</a>", " residential real estate</a>", 1), 1)
            break
    return html, deleted


if __name__ == "__main__":
    banner("A1 vs C1: register rederivation")
    names = iso_name_table()
    print(f"  country-name table: {len(names)} names from "
          f"/usr/share/zoneinfo/iso3166.tab + EBA TR_Metadata Country sheet")

    paths = [os.path.join(RAW, "esrb", f) for f in
             ("warnings_index.html", "recommendations_index.html")]
    manifest = open(os.path.join(RAW, "MANIFEST.md")).read()
    texts = []
    for p in paths:
        raw = open(p, "rb").read()
        sha = hashlib.sha256(raw).hexdigest()
        ok = sha in manifest
        print(f"  {os.path.basename(p)} sha256 {sha[:16]}... in MANIFEST: {ok}")
        assert ok, f"sha256 mismatch for {p}"
        texts.append(raw.decode("utf-8", errors="replace"))

    st = json.load(open(os.path.join(RESULTS, "stage0.json")))
    reg = st["checks"]["1_register"]
    pipe_reg = pd.DataFrame(reg["register"])
    pipe_year = {}
    for _, r in pipe_reg.iterrows():
        y = int(str(r["adopted"]).split()[-1])
        pipe_year[r["country"]] = min(pipe_year.get(r["country"], 9999), y)
    reference = {"n_acts": reg["acts_country_specific"],
                 "warned": reg["warned_union"],
                 "adoption_year": pipe_year,
                 "published": dict(zip(pipe_reg["identifier"],
                                       pipe_reg["published"]))}
    print(f"  pipeline reference: {reference['n_acts']} country-specific acts, "
          f"{len(reference['warned'])} warned")

    # CONTROL-FALSE
    bad, ndel = corrupt(texts[0])
    cf = run_a1([bad, texts[1]], reference, names)
    print(f"  CONTROL-FALSE (deleted {ndel} 2016 RRE entries, 1 title "
          f"rewritten): acts {cf['n_country_acts']}, warned "
          f"{cf['n_warned']} -> {cf['verdict']} {cf['triggers']}")

    # CONTROL-TRUE: identity round trip through the same comparison code
    self_ref_probe = run_a1(texts, reference, names)
    self_ref = {"n_acts": self_ref_probe["n_country_acts"],
                "warned": self_ref_probe["warned"],
                "adoption_year": self_ref_probe["adoption_year"],
                "published": self_ref_probe["published"]}
    ct = run_a1(texts, self_ref, names)
    print(f"  CONTROL-TRUE (identity round trip): {ct['verdict']} "
          f"{ct['triggers']}")

    adm = admissibility(cf["verdict"], ct["verdict"])
    real = run_a1(texts, reference, names)
    print(f"  REAL: acts {real['n_country_acts']}, warned {real['n_warned']} "
          f"{real['warned']}")
    print(f"  REAL verdict {real['verdict']} triggers {real['triggers']} "
          f"pub mismatches {real['publication_mismatches']}")
    print(f"  attack_admissible = {adm}")

    write_part("a1", {
        "attack": "A1", "claim": "C1",
        "control_false_verdict": cf["verdict"], "control_false": cf,
        "control_true_verdict": ct["verdict"], "control_true": ct,
        "attack_admissible": adm,
        "verdict": real["verdict"] if adm else None,
        "real": real,
        "name_table_size": len(names)})
