# UK33 G1 step 2: the harmonised denominator table, one row per jurisdiction
# per definition, every value parsed from a file on disk. SEED=0.
#
# Definitions (the denominator-integrity attack varies over these):
#   active    - regulator-reported active suppliers, national scope, electricity
#   registered- register / licence count where the register distinguishes it
#   custbase  - customer base (metering/delivery points) for per-customer cuts
#
# Sources: ACM licence register (NL, on disk), BNetzA Monitoringbericht 2022
# (DE), ERU souhrnna publikace 2021 (CZ), CNMC informe minorista 2021 (ES),
# CRE observatoire T4 2021 (FR), UK-2 census panel (GB, owned).

import json
import re
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd
import fitz
import lxml.html

np.random.seed(0)

WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
SRC = RAW / "sources"
PROC = WS / "data" / "processed"
RES = WS / "results"
UK2 = WS.parent / "UK02-supplier-failure"

rows = []
out = {"run_date": "2026-07-24"}


def norm(s):
    return " ".join(unicodedata.normalize("NFC", s).split())


def add(jur, definition, value, asof, source, note=""):
    rows.append(dict(jurisdiction=jur, definition=definition, value=value,
                     asof=asof, source=source, note=note))
    print(f"  {jur:5s} {definition:10s} {value:>12,.0f}  ({asof})  {note[:60]}")


print("=" * 78)
print("UK33 G1: denominators")
print("=" * 78)

# ---------------------------------------------------------------- NL --------
print("\n--- NL: ACM licence register ---")
NL_MONTHS = {m: i + 1 for i, m in enumerate(
    ["januari", "februari", "maart", "april", "mei", "juni", "juli",
     "augustus", "september", "oktober", "november", "december"])}


def nl_date(txt):
    m = re.search(r"(\d{1,2})\s+([a-z]+)\s+(\d{4})", txt, re.I)
    if not m or m.group(2).lower() not in NL_MONTHS:
        return None
    return (f"{int(m.group(3)):04d}-{NL_MONTHS[m.group(2).lower()]:02d}-"
            f"{int(m.group(1)):02d}")


root = lxml.html.parse(str(SRC / "acm_vergunninghouders.html")).getroot()
tables = root.xpath("//table")
CUT = "2021-09-01"
counts = {}
for ti, fuel in ((1, "electricity"), (3, "gas")):
    holders = {}
    for tr in tables[ti].xpath(".//tr"):
        cells = [norm(c.text_content()) for c in tr.xpath("./th|./td")]
        if len(cells) < 2 or not cells[0] or cells[0].startswith("Naam "):
            continue
        name, status = cells[0].rstrip(" ."), " ".join(cells[1:])
        gr = re.search(r"Verleend[,.]?\s*([\d]{1,2}\s+[a-z]+\s+\d{4})",
                       status, re.I)
        wd = re.search(r"Ingetrokken[,.]?\s*([\d]{1,2}\s+[a-z]+\s+\d{4})",
                       status, re.I)
        d_gr = nl_date(gr.group(1)) if gr else None
        d_wd = nl_date(wd.group(1)) if wd else None
        rec = holders.setdefault(name, {"granted": None, "withdrawn": None})
        if d_gr and (rec["granted"] is None or d_gr < rec["granted"]):
            rec["granted"] = d_gr
        if d_wd and (rec["withdrawn"] is None or d_wd < rec["withdrawn"]):
            rec["withdrawn"] = d_wd
    active = sum(1 for r in holders.values()
                 if (r["granted"] is None or r["granted"] <= CUT)
                 and (r["withdrawn"] is None or r["withdrawn"] > CUT))
    n_nogrant = sum(1 for r in holders.values() if r["granted"] is None
                    and r["withdrawn"] is None)
    counts[fuel] = active
    print(f"NL {fuel}: {len(holders)} holders on the register page, "
          f"{active} active at {CUT} ({n_nogrant} rows carry no Verleend "
          f"date and are counted active if not withdrawn)")
add("NL", "active", counts["electricity"], CUT,
    "ACM register (sources/acm_vergunninghouders.html)",
    "electricity supply licences in force (granted<=cut, not withdrawn)")
add("NL", "registered", counts["electricity"], CUT,
    "ACM register (same page)",
    "the ACM register lists licences only; registered=active by construction")

# ---------------------------------------------------------------- DE --------
print("\n--- DE: BNetzA Monitoringbericht 2022 ---")
mb = norm("\n".join(p.get_text()
                    for p in fitz.open(RAW /
                                       "bnetza_monitoringbericht_energie_2022.pdf")))
m = re.search(r"(\d)\.\s?(\d{3}) Stromlieferanten \(juristische Personen\)", mb)
de_supp = int(m.group(1) + m.group(2)) if m else None
print(f"Electricity suppliers (juristische Personen) underlying the 2021 "
      f"monitoring survey: {de_supp}")
m2 = re.search(r"(\d)\.\s?(\d{3}) Stromlieferanten\)", mb)
de_supp_prev = int(m2.group(1) + m2.group(2)) if m2 else None
print(f"Prior year (2020): {de_supp_prev}")
mlok = re.search(r"(?:rund |ca\. )?(\d{2}),(\d) Millionen Marktlokationen", mb)
de_mlok = None
if mlok:
    de_mlok = int(round((int(mlok.group(1)) + int(mlok.group(2)) / 10) * 1e6))
    print(f"Electricity Marktlokationen: {de_mlok:,}")
else:
    m3 = re.search(r"(\d{2}),(\d) Mio\.? Marktlokationen", mb)
    if m3:
        de_mlok = int(round((int(m3.group(1)) + int(m3.group(2)) / 10) * 1e6))
        print(f"Electricity Marktlokationen: {de_mlok:,}")
    else:
        print("Marktlokationen total not matched; per-customer DE cut will "
              "fall back to the household figure if present")
add("DE", "active", de_supp, "2021",
    "BNetzA Monitoringbericht 2022 (on disk)",
    "electricity suppliers (legal persons) in the monitoring population")
add("DE", "registered", de_supp, "2021",
    "BNetzA Monitoringbericht 2022",
    "no separate licence register in DE (notification regime); same figure")
if de_mlok:
    add("DE", "custbase", de_mlok, "2021", "BNetzA Monitoringbericht 2022",
        "electricity Marktlokationen (metering locations)")

# ---------------------------------------------------------------- CZ --------
print("\n--- CZ: ERU souhrnna publikace 2021 + rocni zprava 2021 ---")
sp = norm("\n".join(p.get_text()
                    for p in fitz.open(RAW / "eru_souhrnna_publikace_2021.pdf")))
m = re.search(r"celkem (\d{2,3}) aktivních dodavatelů", sp)
cz_act = int(m.group(1)) if m else None
m = re.search(r"Počet aktivních dodavatelů elektřiny \[-\] ((?:\d+ )+)", sp)
cz_series = [int(x) for x in m.group(1).split()] if m else []
print(f"Active electricity suppliers 2021: {cz_act} (series 2016-2021: "
      f"{cz_series})")
m = re.search(r"(\d{2,3}) aktivních obchodníků s plynem", sp)
cz_gas_act = int(m.group(1)) if m else None
m = re.search(r"Počet registrovaných dodavatelů \[-\] ((?:\d+ )+)", sp)
cz_gas_reg = [int(x) for x in m.group(1).split()] if m else []
print(f"Gas: active {cz_gas_act}, registered series {cz_gas_reg}")
rz = norm("\n".join(p.get_text()
                    for p in fitz.open(RAW / "eru_rocni_zprava_elektro_2021.pdf")))
# electricity delivery points: the labelled "Pocet odberných míst [-]" series
# (year-indexed, ending at 2021). The earlier "Celkem VO z vvn" table region
# is a chart in the PDF and linearises into a garbled digit run, so it is not
# used. The value below is cross-validated against eru_rocni_zprava_elektro_2022
# (same 2021 figure, as the penultimate entry of that report's series).
i_om = rz.find("Počet odběrných míst [-]")
cz_om = None
if i_om >= 0:
    seg = rz[i_om:i_om + 220]
    seg = seg[:seg.find("ČEPS")] if "ČEPS" in seg else seg
    # each value is formatted "X XXX XXX" (1-3-3 space grouping, millions)
    om_series = [int(x.replace(" ", "")) for x in re.findall(r"\d \d{3} \d{3}",
                                                             seg)]
    om_series = [v for v in om_series if 5_000_000 < v < 7_000_000]
    cz_om = om_series[-1] if om_series else None  # last entry = 2021
    print(f"CZ electricity delivery-points series (Pocet odberných míst): "
          f"{om_series}")
print(f"Electricity delivery points (OM), total 2021: "
      f"{cz_om:,}" if cz_om else "CZ OM total not matched")
m = re.search(r"(\d) (\d{3}) (\d{3}) OPM odebírajících plyn", sp)
cz_gas_om = int("".join(m.groups())) if m else None
print(f"Gas delivery points (OPM), regional DS, end-2021: "
      f"{cz_gas_om:,}" if cz_gas_om else "CZ gas OPM not matched")
add("CZ", "active", cz_act, "2021",
    "ERU souhrnna publikace 2021 (Tabulka 6)",
    "active electricity suppliers (OPM in more than one distribution area)")
add("CZ", "registered", cz_act, "2021",
    "ERU souhrnna publikace 2021",
    "electricity register count not published in this source; active used, "
    "stated as a harmonisation gap (gas: 256 registered vs 121 active)")
if cz_om:
    base = cz_om + (cz_gas_om or 0)
    add("CZ", "custbase", base, "2021",
        "ERU rocni zprava 2021 (electricity delivery-points series, cross-"
        "checked vs the 2022 report) + souhrnna publikace 2021 (gas OPM)",
        "electricity plus gas delivery points; matches the EC crisis total's "
        "electricity-plus-gas final-customer scope")

# ---------------------------------------------------------------- ES --------
print("\n--- ES: CNMC informe minorista 2021 ---")
cn = norm("\n".join(p.get_text()
                    for p in fitz.open(RAW / "cnmc_minorista_2021_informe.pdf")))
m = re.search(r"(\d{3}) comercializadores de energía eléctrica y (\d{2,3}) "
              r"comercializadores de gas natural suministraron", cn)
es_act, es_gas_act = (int(m.group(1)), int(m.group(2))) if m else (None, None)
m = re.search(r"comercializadores de electricidad registrados ascendía a "
              r"(\d{3})", cn)
es_reg = int(m.group(1)) if m else None
m = re.search(r"(\d{2}) ceses \((\d) por inhabilitación\)", cn)
es_ceses, es_inhab = (int(m.group(1)), int(m.group(2))) if m else (None, None)
m = re.search(r"Número de clientes de electricidad ([\d.]+) clientes", cn)
es_clients = int(m.group(1).replace(".", "")) if m else None
print(f"Active electricity comercializadores (>=1 final customer, 2021): "
      f"{es_act}; gas: {es_gas_act}")
print(f"Registered electricity comercializadores at 2021-12-31: {es_reg}")
print(f"Electricity cessations 2021: {es_ceses} ({es_inhab} by "
      f"disqualification)")
print(f"Electricity customers: {es_clients:,}" if es_clients else "?")
add("ES", "active", es_act, "2021",
    "CNMC IS/DE/027/22 informe minorista 2021 (on disk)",
    "comercializadores with at least one final customer in 2021")
add("ES", "registered", es_reg, "2021-12-31", "CNMC IS/DE/027/22",
    "registered electricity comercializadores")
if es_clients:
    add("ES", "custbase", es_clients, "2021", "CNMC IS/DE/027/22",
        "electricity customers")
out["es_ceses_2021"] = dict(ceses=es_ceses, by_inhabilitacion=es_inhab)

# ---------------------------------------------------------------- FR --------
print("\n--- FR: CRE observatoire T4 2021, Tableau 3 ---")
d = fitz.open(RAW / "cre_observatoire_detail_T4_2021.pdf")
STOP = {"Fournisseurs", "Marques commerciales", "Grands sites",
        "non résidentiels", "Sites moyens non résidentiels",
        "Petits sites non résidentiels", "Sites résidentiels",
        "Fournisseurs alternatifs d’électricité",
        "Fournisseurs historiques d’électricité", "Sources :",
        "Grands sites non résidentiels"}
alt, hist = [], []
mode = None
for pi in range(len(d)):
    pt = d[pi].get_text()
    if "Tableau 3" not in pt or "energie-info" not in pt:
        continue
    for line in (ln.strip() for ln in pt.splitlines()):
        if not line:
            continue
        if line.startswith("Fournisseurs alternatifs"):
            mode = "alt"
            continue
        if line.startswith("Fournisseurs historiques"):
            mode = "hist"
            continue
        if line.startswith("Sources :"):
            mode = None
            continue
        if mode is None or line in STOP:
            continue
        if re.match(r"^\d", line) or "OBSERVATOIRE" in line or "/61" in line:
            continue
        if re.match(r"^(Tableau|Partie|Le tableau|•|Mis en ligne|Un "
                    r"fournisseur|il |Nom et marque)", line):
            mode = mode if line.startswith("Tableau") else mode
            if line.startswith("Tableau"):
                continue
            mode = None
            continue
        if len(line) < 3 or len(line) > 40:
            continue
        (alt if mode == "alt" else hist).append(line)
alt = sorted(set(alt))
hist = sorted(set(hist))
print(f"National ACTIVE electricity suppliers at 2021-12-31 (energie-info "
      f"register x network operators): {len(alt)} alternative + {len(hist)} "
      f"historic = {len(alt) + len(hist)}")
print("  alternative:", ", ".join(alt))
print("  historic  :", ", ".join(hist))
t4 = norm("\n".join(p.get_text() for p in d))
m = re.search(r"près de (\d{2}) fournisseurs non nationaux", t4)
fr_nonnat = int(m.group(1)) if m else None
print(f"Non-national suppliers active (local incumbents plus local "
      f"alternatives): about {fr_nonnat}")
m = re.search(r"(\d{2}),(\d) millions de sites résidentiels", t4)
fr_res = None
if m:
    fr_res = int(round((int(m.group(1)) + int(m.group(2)) / 10) * 1e6))
else:
    m = re.search(r"Nombre de sites \(en millions\)[^0-9]*(\d{2}),(\d)", t4)
    if m:
        fr_res = int(round((int(m.group(1)) + int(m.group(2)) / 10) * 1e6))
print(f"Residential electricity sites: "
      f"{fr_res:,}" if fr_res else "FR residential sites total not matched "
      "in first regex pass (extracted below if a fallback hits)")
if not fr_res:
    m = re.search(r"33,9 millions", t4)
    if m:
        fr_res = 33_900_000
        print(f"Fallback: 33.9 million residential sites phrase found -> "
              f"{fr_res:,}")
fr_named_active = len(alt) + len(hist)
add("FR", "active", fr_named_active, "2021-12-31",
    "CRE Observatoire T4 2021, Tableau 3 (parsed list printed above)",
    "national active electricity suppliers; excludes the just-failed "
    "Hydroption (active count is post-failure)")
if fr_nonnat:
    add("FR", "registered", fr_named_active + fr_nonnat, "2021-12-31",
        "CRE Observatoire T4 2021 (Tableau 3 + 'pres de 40 fournisseurs non "
        "nationaux')", "national active plus non-national suppliers")
if fr_res:
    add("FR", "custbase", fr_res, "2021-12-31", "CRE Observatoire T4 2021",
        "residential electricity sites")

# ---------------------------------------------------------------- GB --------
print("\n--- GB: UK-2 census panel (owned) ---")
cen = pd.read_csv(UK2 / "data" / "processed" / "census_quarterly.csv") \
    .set_index("quarter")
gb_act = int(cen.loc["2021Q3", "active_suppliers_soq"])
print(f"Active domestic suppliers, start of 2021Q3 (Ofgem portal counting "
      f"basis): {gb_act}")
add("GB", "active", gb_act, "2021-07-01",
    "UK-2 census panel (Ofgem data portal, owned)",
    "active domestic suppliers, start-of-quarter, look-ahead free")
add("GB", "registered", gb_act, "2021-07-01", "UK-2 census panel",
    "licensed-but-inactive count not in the owned panel; active used, "
    "stated as a harmonisation gap")

# ------------------------------------------------------------ write ---------
den = pd.DataFrame(rows)
den.to_csv(PROC / "denominators.csv", index=False)
print(f"\nWritten: {PROC / 'denominators.csv'} ({len(den)} rows)")
out["denominators"] = rows
with open(RES / "g1_denominators.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print(f"Written: {RES / 'g1_denominators.json'}")
