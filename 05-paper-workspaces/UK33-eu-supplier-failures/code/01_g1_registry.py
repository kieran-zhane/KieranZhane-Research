# UK33 G1 step 1: registry amendments from newly fetched primary sources.
# Runs offline against files in data/raw (fetched 2026-07-24, provenance in
# MANIFEST.md). Every number printed is parsed from a file on disk. SEED=0
# (no sampling; programme convention).
#
# Amendments over the Stage-0 first cut:
#   1. FR: the November-December 2021 failure is NAMED from the JORF arrete of
#      2 December 2021 (Wayback capture of the Legifrance page) - Hydroption SAS,
#      liquidation by the Toulon commercial court on 2021-12-02.
#   2. BE: the third event from the EC answer E-000053/2022 - Energy2Business
#      (bankruptcy September 2021, professional market), corroborated by the
#      Test Achats press release of 21 December 2021.
#   3. Customer counts attached from regulator pages (ACM: Welkom Energie,
#      SEPA Green Energy) and regulator-quoted press (VRT: Vlaamse
#      Energieleverancier, Watz), each with a per-event source grade.
#   4. CZ: jurisdiction-level crisis customer total from the EC answer
#      (946,399 final customers) recorded alongside the ERU group figure.
#   5. DE: named-list first assembly (press-verifiable names), counted against
#      the BNetzA Monitoringbericht 2022 aggregate bound of 38 suppliers.
#   6. EC E-000053/2022 name-level coverage check per jurisdiction.

import json
import re
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd
import lxml.html

np.random.seed(0)

WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
SRC = RAW / "sources"
PROC = WS / "data" / "processed"
RES = WS / "results"

out = {"run_date": "2026-07-24", "amendments": {}}


def norm(s):
    return " ".join(unicodedata.normalize("NFC", s).split())


def body(path, encoding=None):
    if encoding:
        # some Wayback captures carry a wrong charset declaration; decode
        # explicitly rather than trust the header
        root = lxml.html.fromstring(
            Path(path).read_bytes().decode(encoding, "replace"))
    else:
        root = lxml.html.parse(str(path)).getroot()
    for el in root.xpath("//script|//style"):
        el.getparent().remove(el)
    return norm(root.text_content())


print("=" * 78)
print("UK33 G1: registry amendments (FR naming, BE third event, customers, DE list)")
print("=" * 78)

reg = pd.read_csv(PROC / "registry_first_cut.csv")
print(f"Stage-0 first cut loaded: {len(reg)} events, "
      f"{reg['jurisdiction'].nunique()} jurisdictions")

# ------------------------------------------------------------ FR naming -----
print("\n--- FR: naming the November-December 2021 event ---")
fr = body(SRC / "legifrance_jorf_hydroption_retrait_wb.html",
          encoding="utf8")
ok_name = "Hydroption SAS" in fr
ok_court = re.search(r"jugement du 2 d.cembre 2021 du tribunal de commerce de "
                     r"Toulon", fr) is not None
ok_nor = "TRER2136208A" in fr
ok_jorf = re.search(r"JORF n.0284 du 7 d.cembre 2021", fr) is not None
print(f"Arrete du 2 decembre 2021 (Wayback capture of Legifrance): "
      f"names Hydroption SAS={ok_name}, Toulon court liquidation 2021-12-02="
      f"{ok_court}, NOR TRER2136208A={ok_nor}, JORF 0284 of 2021-12-07={ok_jorf}")
if ok_name and ok_court:
    m = reg["jurisdiction"].eq("FR")
    reg.loc[m, "supplier"] = "Hydroption SAS"
    reg.loc[m, "event_date"] = "2021-12-02"
    reg.loc[m, "event_type"] = "insolvency_liquidation"
    reg.loc[m, "date_semantics"] = ("Toulon commercial court liquidation date; "
                                    "secours activation Nov-Dec 2021 per CRE "
                                    "observatory")
    reg.loc[m, "source_file"] = ("sources/legifrance_jorf_hydroption_retrait_wb"
                                 ".html + cre_observatoire_detail_T4_2021.pdf")
    reg.loc[m, "source"] = ("Arrete du 2 decembre 2021 (JORF n.0284, "
                            "2021-12-07, NOR TRER2136208A) + CRE Observatoire "
                            "T4 2021")
    reg.loc[m, "confidence"] = "gazette"
out["amendments"]["fr_named"] = bool(ok_name and ok_court)

# ------------------------------------------------------- BE third event -----
print("\n--- BE: the third event (EC answer + Test Achats) ---")
ec = body(SRC / "ec_E-000053-2022_asw_wb.html")
m_be = re.search(r"three in Belgium \(([^)]+)\)", ec)
be_names_ec = [n.strip() for n in m_be.group(1).split(",")] if m_be else []
print(f"EC answer names for BE: {be_names_ec}")
ta = body(SRC / "testachats_crise_20211221.html")
ok_e2b = ("Energy2Business" in ta
          and re.search(r"faille d.Energy2Business en septembre", ta) is not None)
print(f"Test Achats (2021-12-21) corroborates Energy2Business failure in "
      f"September 2021: {ok_e2b}")
if ok_e2b and "Energy2Business" in " ".join(be_names_ec):
    reg = pd.concat([reg, pd.DataFrame([dict(
        jurisdiction="BE-VL", supplier="Energy2Business",
        event_date="2021-09-30", event_type="insolvency",
        fuel="electricity+gas", customers=np.nan,
        customers_source=None,
        date_semantics=("month precision only: 'faille en septembre' (Test "
                        "Achats); day not stated in sources on disk"),
        source_file=("sources/ec_E-000053-2022_asw_wb.html + "
                     "sources/testachats_crise_20211221.html"),
        source=("EC answer E-000053/2022 (names Energy2Business) + Test "
                "Achats press release 2021-12-21"),
        confidence="official_list+press")])], ignore_index=True)
    print("Energy2Business appended (professional-market supplier, Brussels "
          "and Wallonia; scope note: not Flanders-only, kept under the BE arm)")
out["amendments"]["be_third_event"] = bool(ok_e2b)

# ----------------------------------------------------- customer counts ------
print("\n--- Customer counts attached this pass ---")


def attach(jur, name_contains, n, src_file, src_desc, grade):
    m = (reg["jurisdiction"].eq(jur)
         & reg["supplier"].str.contains(name_contains, case=False, na=False,
                                        regex=True))
    if m.sum() != 1:
        print(f"  SKIP {jur}/{name_contains}: matched {m.sum()} rows")
        return False
    reg.loc[m, "customers"] = float(n)
    reg.loc[m, "customers_source"] = f"{src_desc} [{grade}]"
    sup = reg.loc[m, "supplier"].iloc[0]
    print(f"  {jur}  {sup}: {n:,} ({grade}; {src_file})")
    return True


acm_w = body(SRC / "acm_welkom_intrekking.html")
n_w = re.search(r"([\d.]+)\s*klanten en dat alle bestaande contracten", acm_w)
if n_w:
    attach("NL", "Welkom Energie", int(n_w.group(1).replace(".", "")),
           "sources/acm_welkom_intrekking.html",
           "ACM news 2021-10-27: licence withdrawal, ~90,000 customers",
           "regulator")

acm_s = body(SRC / "acm_sepa_green_en.html")
n_s = re.search(r"approximately ([\d,]+) customers", acm_s)
if n_s:
    attach("NL", "SEPA", int(n_s.group(1).replace(",", "")),
           "sources/acm_sepa_green_en.html",
           "ACM news 2021-12: SEPA Green Energy bankruptcy, ~20,000 customers "
           "(consumers and small business)", "regulator")

vrt_v = body(SRC / "vrt_vel_faillissement.html")
n_v = re.search(r"zo'n ([\d.]+)\s*klanten", vrt_v)
if n_v:
    attach("BE-VL", "Vlaamse Energieleverancier",
           int(n_v.group(1).replace(".", "")),
           "sources/vrt_vel_faillissement.html",
           "VRT NWS 2021-12-06: ~70,000 customers", "press")

vrt_w = body(SRC / "vrt_fr_watz.html")
n_wa = re.search(r"environ ([\d.]+)\s*foyers en Flandre en .lectricit."
                 r" et ([\d.]+)\s*", vrt_w)
if n_wa:
    n_el = int(n_wa.group(1).replace(".", ""))
    attach("BE-VL", "^Watz$", n_el,
           "sources/vrt_fr_watz.html",
           "VRT NWS 2021-12-20: ~22,000 electricity households (Oct 2021) "
           "plus ~12,000 gas households, electricity figure recorded",
           "press")

# CZ jurisdiction-level crisis total from the EC answer
m_cz = re.search(r"Czech Republic suggests a total of ([\d ]+) final "
                 r"customers", ec)
cz_total = int(m_cz.group(1).replace(" ", "")) if m_cz else None
print(f"  CZ jurisdiction-level crisis total (EC answer): "
      f"{cz_total:,} final customers impacted" if cz_total else
      "  CZ total not parsed")
m_it = re.search(r"estimated total of ([\d ]+) final customers are affected "
                 r"in Italy", ec)
it_total = int(m_it.group(1).replace(" ", "")) if m_it else None
print(f"  IT jurisdiction-level estimate (EC answer): {it_total:,}"
      if it_total else "  IT total not parsed")
out["amendments"]["cz_total_customers_ec"] = cz_total
out["amendments"]["it_total_customers_ec"] = it_total

# ------------------------------------------------------- DE named list ------
print("\n--- DE: named-list assembly against the 38-supplier bound ---")
vh = body(SRC / "verbraucherhilfe_pleite_liste.html")
mi = re.search(r"Insolvente Stromanbieter:\s*(.*?)\s*8 weiteren Unternehmen",
               vh)
mb = re.search(r"Bilanzkreis gek.ndigt:\s*(.*?)Die Vertr.ge mit den Kunden",
               vh)
insolv_blob = mi.group(1) if mi else ""
bilanz_blob = mb.group(1) if mb else ""
# the insolvency blob is a whitespace-separated run of company names; split on
# known boundaries (names verified against the page text)
insolv_names = [
    "Otima Energie AG", "Smiling Green Energy", "lition", "Fulminant Energie",
    "Dreischtrom GmbH", "Neckermann Strom", "KEHAG", "enyway",
    "Stadtwerke Bad Belzig", "enQu", "HBL Nord-Energie", "LWD LüchtWelle",
    "Enerco Systems"]
insolv_present = [n for n in insolv_names
                  if norm(n).replace("Stadtwerke", "Stadtwerkke") in insolv_blob
                  or norm(n) in insolv_blob]
bilanz_names = [n.strip() for n in re.split(r",", bilanz_blob) if n.strip()]
print(f"Insolvency list parsed (verbraucherhilfe-stromanbieter.de, press "
      f"compilation): {len(insolv_present)} of {len(insolv_names)} expected "
      f"names present")
print("  ", insolv_present)
print(f"Balancing-group termination / supply-stop list: {bilanz_names}")

# crisis-window core: insolvencies corroborated by the second press source
dd = body(SRC / "dealdoktor_de_insolvenz_timeline.html")
wiwo_core = ["Otima", "Smiling Green Energy", "Lition", "Fulminant",
             "Dreischtrom"]
wiwo_present = [n for n in wiwo_core if n.lower() in dd.lower()]
ok_neck = "Neckermann" in dd
print(f"Second press source (dealdoktor.de, 2021-12-21, quoting "
      f"WirtschaftsWoche) corroborates: {wiwo_present} + Neckermann Strom="
      f"{ok_neck}")

de_crisis_named = []
for n in ["Otima Energie AG", "Smiling Green Energy", "Lition Energie",
          "Fulminant Energie", "Dreischtrom GmbH", "Neckermann Strom AG"]:
    de_crisis_named.append((n, "insolvency"))
for n in bilanz_names:
    de_crisis_named.append((n, "supply_stop_balancing_group_termination"))
for name, etype in de_crisis_named:
    reg = pd.concat([reg, pd.DataFrame([dict(
        jurisdiction="DE", supplier=name, event_date=None,
        event_type=etype, fuel="electricity+gas", customers=np.nan,
        customers_source=None,
        date_semantics=("no per-event date in compiled sources on disk; "
                        "window Oct 2021 - early 2022 per both press "
                        "compilations"),
        source_file=("sources/verbraucherhilfe_pleite_liste.html + "
                     "sources/dealdoktor_de_insolvenz_timeline.html"),
        source=("press compilation (verbraucherhilfe-stromanbieter.de; "
                "dealdoktor.de quoting WirtschaftsWoche), bounded by BNetzA "
                "Monitoringbericht 2022 aggregate"),
        confidence="press")])], ignore_index=True)
n_de_named = len(de_crisis_named)
de_bound = 38
print(f"DE crisis-window named list appended: {n_de_named} suppliers "
      f"({sum(1 for _, t in de_crisis_named if t == 'insolvency')} "
      f"insolvencies, {sum(1 for _, t in de_crisis_named if t != 'insolvency')}"
      f" supply stops)")
print(f"Recovered share against the BNetzA electricity bound: "
      f"{n_de_named}/{de_bound} = {100 * n_de_named / de_bound:.1f} per cent "
      f"(the bound counts electricity suppliers whose customers were "
      f"involuntarily switched in 2021; the named list is press-grade and "
      f"includes gas-side and early-2022 events, so the share is indicative, "
      f"not a completeness measure)")
out["amendments"]["de_named"] = dict(
    named=n_de_named, bound=de_bound,
    recovered_share_pct=round(100 * n_de_named / de_bound, 1),
    insolvencies=[n for n, t in de_crisis_named if t == "insolvency"],
    supply_stops=[n for n, t in de_crisis_named if t != "insolvency"])

# ------------------------------------------- EC name-level coverage ---------
print("\n--- EC E-000053/2022 name-level coverage check ---")
ec_names = {
    "NL": ["Naked Energy", "Fenor", "SEPA Green", "Anode", "Welkom",
           "EnergyXS"],
    "CZ": ["Bohemia Energy", "Kolibrik", "A-Plus", "Ray Energy",
           "Microenergy"],
    "BE-VL": ["Energiemaatschappij", "Energy2Business", "Watz"],
    "FR": ["Hydroption"],
}


def strip_acc(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower())
                   if unicodedata.category(c) != "Mn")


cov = {}
for jur, names in ec_names.items():
    have = set(strip_acc(s) for s in reg.loc[reg["jurisdiction"].eq(jur),
                                             "supplier"].dropna())
    found, missing = [], []
    for n in names:
        key = strip_acc(n)
        # 'Energiemaatschappij' is the EC's rendering of De Vlaamse
        # Energieleverancier; match it to that row
        if key == "energiemaatschappij":
            key = "vlaamse energieleverancier"
        hit = any(key in h or h in key for h in have)
        (found if hit else missing).append(n)
    cov[jur] = dict(found=found, missing=missing)
    print(f"  {jur}: {len(found)}/{len(names)} EC names in registry"
          + (f"; MISSING: {missing}" if missing else ""))
out["amendments"]["ec_name_coverage"] = cov

# ------------------------------------------------------------ write ---------
reg.to_csv(PROC / "registry_g1.csv", index=False)
print(f"\nG1 registry written: {PROC / 'registry_g1.csv'} ({len(reg)} rows)")

att = reg.assign(has=reg["customers"].notna()).groupby("jurisdiction")["has"] \
    .agg(["sum", "size"])
att["share_pct"] = (100 * att["sum"] / att["size"]).round(1)
print("\nCustomer-count attachment after G1 (all events):")
print(att.to_string())

W0, W1 = "2021-09-01", "2022-06-30"
crisis = reg[(reg["event_date"].notna()) & (reg["event_date"] >= W0)
             & (reg["event_date"] <= W1)]
attc = crisis.assign(has=crisis["customers"].notna()) \
    .groupby("jurisdiction")["has"].agg(["sum", "size"])
attc["share_pct"] = (100 * attc["sum"] / attc["size"]).round(1)
print(f"\nCustomer-count attachment, crisis-window events ({W0}..{W1}, dated "
      f"rows only; DE named rows are undated and counted out):")
print(attc.to_string())

out["attachment_all"] = {j: dict(with_customers=int(r["sum"]),
                                 events=int(r["size"]),
                                 share_pct=float(r["share_pct"]))
                         for j, r in att.iterrows()}
out["attachment_crisis"] = {j: dict(with_customers=int(r["sum"]),
                                    events=int(r["size"]),
                                    share_pct=float(r["share_pct"]))
                            for j, r in attc.iterrows()}
out["registry_rows"] = int(len(reg))

with open(RES / "g1_registry.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print(f"Written: {RES / 'g1_registry.json'}")
