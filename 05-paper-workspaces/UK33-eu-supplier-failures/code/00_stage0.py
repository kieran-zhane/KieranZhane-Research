# UK33 Stage-0 identification checks, run offline against files in data/raw.
# Every number printed here is computed from the files on disk. SEED=0 (no
# sampling is used; the seed is set for programme convention only).
#
# Checks (from the wave-3 gate brief):
#  1. Count of named failure events per jurisdiction with dates, and coverage
#     against the EC parliamentary answer E-000053/2022 tally (~23 failures
#     from September 2021: 6 NL, 5 CZ, 3 BE, several IT).
#  2. Can customer counts be attached per event, and for what share.
#  3. Can a backward-priced-rigidity exposure measure be constructed per
#     jurisdiction (regulated-tariff reset lag vs wholesale spot) for at least
#     three regimes.
#  4. The GB anchor loads from the UK-2 workspace.

import json
import re
import sys
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd
import fitz  # PyMuPDF
import lxml.html

np.random.seed(0)

WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
SRC = RAW / "sources"
PROC = WS / "data" / "processed"
RES = WS / "results"
UK2 = WS.parent / "UK02-supplier-failure"

PROC.mkdir(parents=True, exist_ok=True)
RES.mkdir(parents=True, exist_ok=True)

out = {"run_date": "2026-07-23", "checks": {}}
events = []  # harmonised first-cut registry rows


def norm(s):
    return " ".join(unicodedata.normalize("NFC", s).split())


print("=" * 78)
print("UK33 Stage-0: European supplier-failure census, first-cut registry")
print("=" * 78)

# ---------------------------------------------------------------- NL (ACM) --
print("\n--- NL: ACM register, withdrawn (ingetrokken) supply licences ---")
NL_MONTHS = {m: i + 1 for i, m in enumerate(
    ["januari", "februari", "maart", "april", "mei", "juni", "juli",
     "augustus", "september", "oktober", "november", "december"])}

root = lxml.html.parse(str(SRC / "acm_vergunninghouders.html")).getroot()
tables = root.xpath("//table")
nl_rows = {}
for ti, fuel in ((1, "electricity"), (3, "gas")):
    for tr in tables[ti].xpath(".//tr"):
        cells = [norm(c.text_content()) for c in tr.xpath("./th|./td")]
        if len(cells) < 2 or not cells[0] or cells[0].startswith("Naam "):
            continue
        name, status = cells[0], cells[1]
        m = re.search(r"Ingetrokken[,.]?\s*(\d{1,2})\s+([a-z]+)\s+(\d{4})",
                      status, re.I)
        if not m:
            continue
        d, mon, y = int(m.group(1)), m.group(2).lower(), int(m.group(3))
        if mon not in NL_MONTHS:
            continue
        date = f"{y:04d}-{NL_MONTHS[mon]:02d}-{d:02d}"
        # dedup key: strip trailing dots/spaces so 'X B.V' and 'X B.V.' merge
        key = name.rstrip(" .")
        nl_rows.setdefault(key, {"name": name, "fuels": set(), "dates": set()})
        nl_rows[key]["fuels"].add(fuel)
        nl_rows[key]["dates"].add(date)

for key, v in sorted(nl_rows.items()):
    name = v["name"]
    date = min(v["dates"])  # earliest withdrawal across fuels
    events.append(dict(
        jurisdiction="NL", supplier=name, event_date=date,
        event_type="licence_withdrawal",
        fuel="+".join(sorted(v["fuels"])), customers=None,
        customers_source=None, date_semantics="ACM withdrawal date",
        source_file="sources/acm_vergunninghouders.html",
        source="ACM register of energy supply licences (ingetrokken)",
        confidence="register"))

nl_named = [e for e in events if e["jurisdiction"] == "NL"]
nl_dates = sorted(e["event_date"] for e in nl_named)
nl_crisis = [e for e in nl_named
             if "2021-09-01" <= e["event_date"] <= "2022-06-30"]
print(f"NL named withdrawn-licence suppliers (deduped across fuels): "
      f"{len(nl_named)}")
print(f"NL withdrawal-date range: {nl_dates[0]} to {nl_dates[-1]}")
print(f"NL withdrawals dated Sep 2021 - Jun 2022 (crisis window, register "
      f"date semantics): {len(nl_crisis)}")
for e in nl_crisis:
    print(f"   {e['event_date']}  {e['supplier']}  [{e['fuel']}]")
out["checks"]["nl"] = dict(named=len(nl_named), crisis_window=len(nl_crisis),
                           date_min=nl_dates[0], date_max=nl_dates[-1])

# ---------------------------------------------------------------- CZ (ERU) --
print("\n--- CZ: ERU named ceased-supplier lists (Wayback snapshot of the "
      "regulator's own page, 2022-05-20) ---")
root = lxml.html.parse(str(SRC / "eru_seznam_wayback_20220520.html")).getroot()
txt = norm(root.text_content())

# The page carries two sections, electricity then gas, each a flat sequence:
# supplier name, 'kontakt', deadline info, optional licence-cancellation date.
def parse_cz_section(seg):
    # split on 'kontakt' boundaries; the token before each 'kontakt' ends a name
    entries = []
    parts = seg.split(" kontakt ")
    # first part is the header + first name; last part is trailing info
    header = parts[0]
    m = re.search(r"Datum zrušení licence\s+(.*)$", header)
    prev_name = m.group(1).strip() if m else header
    for part in parts[1:]:
        info = part
        # the next supplier name is the tail of this part (after the info);
        # names are TitleCase company strings ending in s.r.o./a.s./SE etc.
        mm = re.search(
            r"(?:(\d{2}\.\d{2}\.\d{4})\s*)?([A-ZÀ-Ž][^ ].*?)$", info)
        nxt = mm.group(2).strip() if mm else ""
        dpi = re.search(r"Režim DPI skončil \((\d{2}\.\d{2}\.\d{4})\)",
                        part)
        lic = re.findall(r"(\d{2}\.\d{2}\.\d{4})", part)
        entries.append((prev_name, dpi.group(1) if dpi else None, lic))
        prev_name = nxt
    return entries


def cz_date(d):
    if not d:
        return None
    dd, mm_, yy = d.split(".")
    return f"{yy}-{mm_}-{dd}"


i_el = txt.find("Elektřina: Do kdy je potřeba změnit dodavatele")
i_ga = txt.find("Plyn: Do kdy je potřeba změnit dodavatele")
i_end = txt.find("Aktuality", i_ga) if i_ga >= 0 else len(txt)
cz = {}
for seg, fuel in ((txt[i_el:i_ga], "electricity"), (txt[i_ga:i_end], "gas")):
    # constrain to the list part: starts after the column headers
    j = seg.find("Datum zrušení licence")
    body = seg[j:]
    # supplier names are followed by ' kontakt'
    for m in re.finditer(
            r"([A-ZÀ-Ž][\w&À-ž .,'–-]{2,60}?)\s+kontakt\s+"
            r"(.{0,120}?)(?=(?:[A-ZÀ-Ž][\w&À-ž .,'–-]{2,60}?\s+kontakt)|$)",
            body):
        name = m.group(1).strip(" .,")
        info = m.group(2)
        if len(name) < 3 or name.startswith("Datum"):
            continue
        dpi = re.search(r"DPI skončil \((\d{2}\.\d{2}\.\d{4})\)", info)
        # licence cancellation date = last dd.mm.yyyy in info not inside DPI ()
        info_wo = re.sub(r"\(\d{2}\.\d{2}\.\d{4}\)", "", info)
        lic = re.findall(r"(\d{2}\.\d{2}\.\d{4})", info_wo)
        rec = cz.setdefault(name, {"fuels": set(), "dpi_end": None,
                                   "lic": None})
        rec["fuels"].add(fuel)
        if dpi:
            rec["dpi_end"] = rec["dpi_end"] or cz_date(dpi.group(1))
        if lic:
            rec["lic"] = rec["lic"] or cz_date(lic[-1])

for name, v in sorted(cz.items()):
    # failure-date proxy: DPI end minus 6 months (statutory DPI duration),
    # else licence cancellation date, else the snapshot bound.
    proxy = None
    sem = None
    if v["dpi_end"]:
        y, mth, d = map(int, v["dpi_end"].split("-"))
        mth -= 6
        if mth <= 0:
            mth += 12
            y -= 1
        proxy, sem = f"{y:04d}-{mth:02d}-{d:02d}", "DPI end minus 6 months"
    elif v["lic"]:
        proxy, sem = v["lic"], "licence cancellation date"
    events.append(dict(
        jurisdiction="CZ", supplier=name, event_date=proxy,
        event_type="cessation_with_DPI" if v["dpi_end"] else "cessation",
        fuel="+".join(sorted(v["fuels"])), customers=None,
        customers_source=None, date_semantics=sem,
        source_file="sources/eru_seznam_wayback_20220520.html",
        source="ERU ceased-supplier list (Wayback snapshot of eru.cz)",
        confidence="register_snapshot"))

cz_named = [e for e in events if e["jurisdiction"] == "CZ"]
cz_dated = [e for e in cz_named if e["event_date"]]
print(f"CZ named ceased suppliers parsed (deduped across fuels): "
      f"{len(cz_named)}, with a usable event date: {len(cz_dated)}")
for e in cz_named:
    print(f"   {e['event_date'] or '????-??-??'}  {e['supplier']}"
          f"  [{e['fuel']}]  ({e['date_semantics'] or 'no date parsed'})")

# Bohemia group flagship event from the ERU press pages (live site)
boh = norm(lxml.html.parse(str(SRC / "eru_ukoncili_cinnost.html"))
           .getroot().text_content())
m900 = re.search(r"900\s*tisíc", boh)
m15 = re.search(r"15\. října 2021", boh)
print(f"ERU live page confirms Bohemia Energy group: supply ended 15 Oct 2021 "
      f"present={bool(m15)}; ~900 thousand delivery points present={bool(m900)}")
# attach the group customer figure to the BOHEMIA ENERGY entity row
for e in events:
    if e["jurisdiction"] == "CZ" and "BOHEMIA ENERGY" in e["supplier"].upper():
        e["customers"] = 900000
        e["customers_source"] = ("ERU: ~900k delivery points, Bohemia Energy "
                                 "group total (group figure, not per entity)")
cz_group_entities = [e["supplier"] for e in cz_named
                     if e["date_semantics"] == "DPI end minus 6 months"]
print(f"CZ suppliers whose customers passed through DPI (crisis wave): "
      f"{len(cz_group_entities)}")
out["checks"]["cz"] = dict(named=len(cz_named), dated=len(cz_dated),
                           dpi_wave=len(cz_group_entities),
                           bohemia_group_confirmed=bool(m15 and m900))

# ---------------------------------------------------------------- ES (BOE) --
print("\n--- ES: BOE disqualification and customer-transfer orders ---")
es = {}
for f in ["boe_se_inhabilita_titulos.html", "boe_cor_titulos_500.html",
          "boe_traspaso_los_clientes_200.html",
          "boe_traspaso_comercializadora.html"]:
    root = lxml.html.parse(str(SRC / f)).getroot()
    for li in root.xpath('//li[.//a[contains(@href,"BOE-A")]]'):
        t = norm(li.text_content())
        h = lxml.html.tostring(li).decode("utf8", "replace")
        m = re.search(r"BOE-A-(\d{4})-(\d+)", h)
        if not m:
            continue
        bid = m.group(0)
        if not re.search(r"comercializa", t, re.I):
            continue
        if not re.search(r"inhabilita|traspaso", t, re.I):
            continue
        if bid in es and len(es[bid]["title"]) >= len(t):
            continue
        # BOE publication date from 'BOE 302 de 18/12/2021'
        md = re.search(r"BOE \d+ de (\d{2})/(\d{2})/(\d{4})", t)
        date = f"{md.group(3)}-{md.group(2)}-{md.group(1)}" if md else None
        # supplier name heuristics from the title
        name = None
        for pat in [
            r"se inhabilita a(?: la empresa)? (.+?),? para el ejercicio",
            r"se inhabilita para el ejercicio de la actividad de "
            r"comercialización(?: de energía eléctrica)?"
            r"(?: de gas natural)? a (.+?)(?:,? y se determina| y se|\.|$)",
            r"traspaso de (?:los )?clientes de(?: la empresa| la comercializadora)? "
            r"(.+?) a (?:un|la|los)",
        ]:
            mm = re.search(pat, t, re.I)
            if mm:
                name = mm.group(1).strip(" .,")
                break
        es[bid] = dict(title=t, date=date, name=name)

for bid, v in sorted(es.items()):
    events.append(dict(
        jurisdiction="ES", supplier=v["name"] or f"(unparsed title) {bid}",
        event_date=v["date"],
        event_type=("disqualification_transfer"
                    if re.search(r"inhabilita", v["title"], re.I)
                    else "customer_transfer"),
        fuel=("electricity+gas"
              if (re.search(r"gas natural", v["title"], re.I)
                  and re.search(r"el[eé]ctric", v["title"], re.I))
              else "gas" if re.search(r"gas natural", v["title"], re.I)
              else "electricity"),
        customers=None, customers_source=None,
        date_semantics="BOE publication date",
        source_file="sources/boe_*.html", source=f"BOE {bid}",
        confidence="gazette"))

es_named = [e for e in events if e["jurisdiction"] == "ES"]
es_years = pd.Series([e["event_date"][:4] for e in es_named
                      if e["event_date"]]).value_counts().sort_index()
es_crisis = [e for e in es_named
             if e["event_date"] and "2021-09-01" <= e["event_date"] <= "2022-12-31"]
print(f"ES named orders (energy comercializacion, deduped): {len(es_named)}")
print("ES orders by year:")
print(es_years.to_string())
print(f"ES orders in Sep 2021 - Dec 2022: {len(es_crisis)}")
for e in es_crisis:
    print(f"   {e['event_date']}  {e['supplier']}  [{e['fuel']}]")
n_named_ok = sum(1 for e in es_named if not e["supplier"].startswith("(unparsed"))
print(f"ES supplier name parsed from title: {n_named_ok}/{len(es_named)}")
out["checks"]["es"] = dict(named=len(es_named), name_parsed=n_named_ok,
                           by_year={k: int(v) for k, v in es_years.items()},
                           crisis_window=len(es_crisis))

# --------------------------------------------------------------- BE (VREG) --
print("\n--- BE-Flanders: VREG event pages (Wayback snapshots) ---")
vel = norm(lxml.html.parse(str(SRC / "vreg_faillissement_vel_wb.html"))
           .getroot().text_content())
watz = norm(lxml.html.parse(str(SRC / "vreg_watz_wb.html"))
            .getroot().text_content())
ok_vel = ("vonnis van 7 december" in vel
          and "failliet" in vel and "Vlaamse Energieleverancier" in vel)
ok_watz = ("21 december" in watz and "Watz" in watz
           and "Fluvius beëindigt" in watz)
print(f"Vlaamse Energieleverancier bankruptcy, 7 Dec 2021, verified in "
      f"snapshot: {ok_vel}")
print(f"Watz grid-access termination, 21 Dec 2021, verified in snapshot: "
      f"{ok_watz}")
if ok_vel:
    events.append(dict(jurisdiction="BE-VL", supplier="Vlaamse Energieleverancier",
                       event_date="2021-12-07", event_type="insolvency",
                       fuel="electricity+gas", customers=None,
                       customers_source=None,
                       date_semantics="court judgment date",
                       source_file="sources/vreg_faillissement_vel_wb.html",
                       source="VREG news (Wayback)", confidence="regulator_news"))
if ok_watz:
    events.append(dict(jurisdiction="BE-VL", supplier="Watz",
                       event_date="2021-12-21",
                       event_type="grid_access_termination", fuel="electricity+gas",
                       customers=None, customers_source=None,
                       date_semantics="access termination date",
                       source_file="sources/vreg_watz_wb.html",
                       source="VREG news (Wayback)", confidence="regulator_news"))
be_named = [e for e in events if e["jurisdiction"] == "BE-VL"]
out["checks"]["be"] = dict(named=len(be_named), ec_tally=3,
                           note="third BE event not yet sourced; vreg.be "
                                "unreachable live from this network")

# ---------------------------------------------------------------- FR (CRE) --
print("\n--- FR: CRE fourniture de secours (framework + Q4 2021 event) ---")
d = fitz.open(str(RAW / "cre_observatoire_detail_T4_2021.pdf"))
obs = "\n".join(p.get_text() for p in d)
m_ev = re.search(
    r"sur les mois de novembre et décembre, à la suite de la "
    r"défaillance d.un fournisseur, plusieurs milliers de sites ont "
    r"été basculés en fourniture de secours", norm(obs))
print(f"CRE Q4 2021 observatory documents a supplier failure with several "
      f"thousand sites moved to secours (Nov-Dec 2021): {bool(m_ev)}")
d315 = fitz.open(str(RAW / "cre_deliberation_2021-315_fourniture_secours.pdf"))
t315 = "\n".join(p.get_text() for p in d315)
print(f"CRE deliberation 2021-315 (14 Oct 2021) on disk, pages={len(d315)}, "
      f"mentions of secours={len(re.findall('secours', t315))}")
if m_ev:
    events.append(dict(jurisdiction="FR",
                       supplier="(unnamed in regulator files on disk)",
                       event_date="2021-11-01", event_type="secours_activation",
                       fuel="electricity", customers=None,
                       customers_source="CRE: 'plusieurs milliers de sites' "
                                        "(several thousand sites)",
                       date_semantics="observatory window Nov-Dec 2021",
                       source_file="cre_observatoire_detail_T4_2021.pdf",
                       source="CRE Observatoire T4 2021",
                       confidence="regulator_unnamed"))
out["checks"]["fr"] = dict(event_documented=bool(m_ev), named=0,
                           note="named attribution (press: Hydroption) is G1 "
                                "work; Legifrance returns 403 to non-browser "
                                "clients")

# --------------------------------------------------------------- DE (BNetzA) --
print("\n--- DE: BNetzA Monitoringbericht 2022 aggregate bound ---")
dmb = fitz.open(str(RAW / "bnetza_monitoringbericht_energie_2022.pdf"))
mb = norm("\n".join(p.get_text() for p in dmb))
m38 = re.search(
    r"mit Hilfe der Vorjahresangaben von (\d+) Unternehmen auf rund "
    r"([\d.]+) Kunden", mb)
if m38:
    de_n, de_cust = int(m38.group(1)), int(m38.group(2).replace(".", ""))
    print(f"BNetzA (electricity, 2021): suppliers that ended deliveries or "
          f"went insolvent, counted via prior-year filings: {de_n}")
    print(f"BNetzA estimate of customers involuntarily switched: {de_cust:,}")
else:
    de_n, de_cust = None, None
    print("BNetzA aggregate passage not matched")
m_gas = re.search(r"größeren Gaslieferanten", mb)
print(f"Gas-side passage (a larger gas supplier among the exits) present: "
      f"{bool(m_gas)}")
out["checks"]["de"] = dict(aggregate_suppliers=de_n,
                           aggregate_customers=de_cust,
                           named_list_assembled=False,
                           note="named DE list is bounded reconstruction at "
                                "G1; the aggregate bounds its completeness")

# ------------------------------------------------------------- GB (anchor) --
print("\n--- GB: UK-2 anchor loads ---")
gb_fail = pd.read_csv(UK2 / "data" / "raw" / "supplier_failures.csv")
gb_census = pd.read_csv(UK2 / "data" / "processed" / "census_quarterly.csv")
gb_cap = pd.read_csv(UK2 / "data" / "processed" / "cap_periods.csv")
gb_whole = pd.read_csv(UK2 / "data" / "processed" / "wholesale_monthly.csv")
gb_cust = gb_fail["customers_domestic_approx"].notna().sum()
print(f"GB failure events: {len(gb_fail)}; with customer counts: {gb_cust} "
      f"({100*gb_cust/len(gb_fail):.0f}%)")
print(f"GB quarterly census panel: {gb_census.shape[0]} quarters, "
      f"{gb_census.shape[1]} columns")
print(f"GB cap periods: {len(gb_cap)}; wholesale monthly rows: {len(gb_whole)}")
gb_range = (gb_fail["failure_date"].min(), gb_fail["failure_date"].max())
print(f"GB failure-date range: {gb_range[0]} to {gb_range[1]}")
for _, r in gb_fail.iterrows():
    events.append(dict(
        jurisdiction="GB", supplier=r["supplier"],
        event_date=r["failure_date"], event_type=str(r["failure_type"]),
        fuel="electricity+gas",
        customers=(None if pd.isna(r["customers_domestic_approx"])
                   else int(r["customers_domestic_approx"])),
        customers_source=("UK-2 census" if pd.notna(
            r["customers_domestic_approx"]) else None),
        date_semantics="failure date", source_file="UK02 workspace",
        source="UK-2 supplier_failures.csv", confidence="owned_census"))
out["checks"]["gb"] = dict(events=int(len(gb_fail)),
                           with_customers=int(gb_cust),
                           census_quarters=int(gb_census.shape[0]),
                           cap_periods=int(len(gb_cap)))

# ------------------------------------------------ registry + EC coverage ----
print("\n--- Check 1: registry first cut and EC E-000053/2022 coverage ---")
reg = pd.DataFrame(events)
reg.to_csv(PROC / "registry_first_cut.csv", index=False)
counts = reg.groupby("jurisdiction").agg(
    events=("supplier", "size"),
    dated=("event_date", lambda s: s.notna().sum())).reset_index()
print(counts.to_string(index=False))
print(f"Registry first cut written: {PROC / 'registry_first_cut.csv'} "
      f"({len(reg)} rows)")

# EC tally window: failures from September 2021 (answer given Feb 2022, so
# window Sep 2021 - Feb 2022 for comparability). NL register dates lag failure
# dates, so NL is compared on a widened window and flagged.
win = reg[reg["event_date"].notna()].copy()
ec_expect = {"NL": 6, "CZ": 5, "BE-VL": 3}
cov = {}
for j, exp in ec_expect.items():
    if j == "CZ":
        got = int(sum(1 for e in events
                      if e["jurisdiction"] == "CZ"
                      and e["date_semantics"] == "DPI end minus 6 months"))
        sem = "DPI-wave suppliers (failure proxy dates Oct 2021 - Jan 2022)"
    elif j == "NL":
        got = int(((win["jurisdiction"] == "NL")
                   & (win["event_date"] >= "2021-09-01")
                   & (win["event_date"] <= "2022-06-30")).sum())
        sem = "ACM withdrawal dates Sep 2021 - Jun 2022 (administrative lag)"
    else:
        got = int(((win["jurisdiction"] == j)
                   & (win["event_date"] >= "2021-09-01")
                   & (win["event_date"] <= "2022-02-28")).sum())
        sem = "event dates Sep 2021 - Feb 2022"
    cov[j] = dict(expected=exp, first_cut=got, window=sem)
    print(f"EC tally {j}: expected ~{exp}, first cut {got}  ({sem})")
it_note = "IT: several failures per EC answer; no IT arm attempted at Stage-0"
print(it_note)
out["checks"]["ec_coverage"] = dict(cov, IT=it_note)

# ------------------------------------------------ Check 2: customer counts --
print("\n--- Check 2: customer-count attachability ---")
att = reg.assign(has_cust=reg["customers"].notna()).groupby("jurisdiction")[
    "has_cust"].agg(["sum", "size"])
att["share"] = (100 * att["sum"] / att["size"]).round(1)
print(att.to_string())
print("DE aggregate (not per event): "
      f"{de_cust:,} customers across {de_n} suppliers (electricity, 2021)"
      if de_n else "DE aggregate missing")
print("CZ: 900,000 delivery points attached at group level (Bohemia Energy "
      "entity); per-entity split not published in the fetched sources")
print("NL/ES at Stage-0: 0 per cent; routes named in STAGE0.md (ACM decisions "
      "and curator reports; CNMC/CUR filings)")
out["checks"]["customers"] = {
    j: dict(with_customers=int(r["sum"]), events=int(r["size"]),
            share_pct=float(r["share"]))
    for j, r in att.iterrows()}

# ------------------------------------- Check 3: mechanism-arm exposure ------
print("\n--- Check 3: backward-priced-rigidity exposure constructibility ---")
emb = pd.read_csv(RAW / "ember_european_wholesale_monthly.csv")
emb.columns = ["country", "iso3", "date", "price"]
emb["date"] = pd.to_datetime(emb["date"])
need = {"NLD": "NL", "CZE": "CZ", "ESP": "ES", "DEU": "DE", "FRA": "FR",
        "GBR": "GB"}
have = {k: v for k, v in need.items() if k in set(emb["iso3"])}
print(f"Ember monthly price coverage for needed jurisdictions: "
      f"{sorted(have.values())} (of {sorted(need.values())})")
print(f"Ember date range: {emb['date'].min().date()} to "
      f"{emb['date'].max().date()}, rows={len(emb)}")

# regime coding: reset lag of the backward-priced revenue instrument, coded
# from documented rules (sources in SPEC / STAGE0)
regimes = pd.DataFrame([
    ("GB", "Ofgem default tariff cap", 6,
     "cap level fixed ~6 months ahead on a trailing observation window "
     "(UK-2 cap_periods on disk)"),
    ("FR", "TRV regulated tariff (+ bouclier tarifaire from Feb 2022)", 12,
     "annual reset, frozen by the bouclier during the crisis"),
    ("ES", "PVPC regulated tariff", 0,
     "hourly spot indexation in 2021-22 (near-zero repricing lag)"),
    ("DE", "fixed-price contract book / Grundversorgung", 12,
     "contract-length lag; Grundversorgung repriced discretionarily; "
     "Ersatzversorgung semi-monthly only after the July 2022 reform "
     "(documented in Monitoringbericht 2022 on disk)"),
    ("NL", "variable contracts, semi-annual repricing convention", 6,
     "mid-crisis repricing permitted (short lag); fixed books longer"),
    ("CZ", "unregulated contracts; discounter fixed-price books", 12,
     "contract-length lag; DPI price formula applies only after failure"),
], columns=["jurisdiction", "revenue_instrument", "reset_lag_months", "basis"])
regimes.to_csv(PROC / "regime_coding.csv", index=False)
print("Regime coding table written (6 regimes):")
print(regimes[["jurisdiction", "reset_lag_months"]].to_string(index=False))

# exposure first cut: spot in Dec 2021 vs trailing mean over the regime lag
rows = []
for iso, j in have.items():
    s = emb[emb["iso3"] == iso].set_index("date")["price"].sort_index()
    dec21 = s.get(pd.Timestamp("2021-12-01"), np.nan)
    lag = int(regimes.loc[regimes["jurisdiction"] == j,
                          "reset_lag_months"].iloc[0])
    lag_eff = max(lag, 1)
    trail = s.loc["2020-12-01":"2021-11-01"].tail(lag_eff).mean()
    trail12 = s.loc["2020-12-01":"2021-11-01"].mean()
    rows.append(dict(jurisdiction=j, spot_dec2021=round(float(dec21), 2),
                     reset_lag_months=lag,
                     trailing_mean_over_lag=round(float(trail), 2),
                     momentum_gap_lag=round(float(dec21 - trail), 2),
                     momentum_gap_12m=round(float(dec21 - trail12), 2)))
exp = pd.DataFrame(rows).sort_values("momentum_gap_lag", ascending=False)
exp.to_csv(PROC / "exposure_first_cut.csv", index=False)
print("Exposure first cut (EUR/MWh), December 2021 spot vs trailing mean over "
      "each regime's reset lag:")
print(exp.to_string(index=False))
# GB exposure from the owned UK-2 panel (Ember has no GBR rows)
gbq = gb_census.set_index("quarter")
gb_gap6 = float(gbq.loc["2021Q4", "momentum_gap6_gbp"])
gb_gap12 = float(gbq.loc["2021Q4", "momentum_gap12_gbp"])
print(f"GB exposure from the owned UK-2 panel, 2021Q4: momentum gap vs "
      f"6-month trailing = GBP {gb_gap6:.2f} per typical customer-year, vs "
      f"12-month = GBP {gb_gap12:.2f} (UK-2 panel units; cap reset lag 6 "
      f"months). Not directly comparable to the EUR/MWh column above; the "
      f"harmonised per-MWh GB series is G1 work on the owned Ofgem data.")
n_regimes = len(exp) + 1  # five Ember jurisdictions plus GB from UK-2
print(f"Backward-priced exposure constructible at Stage-0 for {n_regimes} "
      f"regimes (requirement: >= 3)")
out["checks"]["mechanism"] = dict(
    regimes_constructible=int(n_regimes),
    ember_countries=sorted(have.values()),
    ember_rows=int(len(emb)),
    exposure=exp.to_dict("records"))

# ------------------------------------------------------------- verdict ------
print("\n" + "=" * 78)
named_total = int(reg["supplier"].notna().sum())
dated_total = int(reg["event_date"].notna().sum())
print(f"Registry first cut: {named_total} events, {dated_total} with dates, "
      f"across {reg['jurisdiction'].nunique()} jurisdictions")

conds = {
    "c1_nl_named_with_dates": len(nl_named) >= 6,
    "c1_cz_named_with_dates": len(cz_dated) >= 5,
    "c1_es_reconstructable_2016plus": len(es_named) >= 10,
    "c1_be_events": len(be_named) >= 2,
    "c1_fr_event_documented": bool(m_ev),
    "c1_de_aggregate_bound": de_n is not None,
    "c1_ec_nl_coverage": cov["NL"]["first_cut"] >= 6,
    "c1_ec_cz_coverage": cov["CZ"]["first_cut"] >= 5,
    "c1_ec_be_coverage": cov["BE-VL"]["first_cut"] >= 3,
    "c2_gb_customer_share_ge_80pct": (gb_cust / len(gb_fail)) >= 0.8,
    "c2_any_nonGB_customer_figure": bool(
        reg[(reg["jurisdiction"] != "GB")]["customers"].notna().any()),
    "c3_exposure_ge_3_regimes": n_regimes >= 3,
    "c4_gb_anchor_loads": len(gb_fail) == 56 and len(gb_cap) > 0,
}
for k, v in conds.items():
    print(f"  {'PASS' if v else 'FAIL'}  {k}")
n_pass = sum(conds.values())
print(f"Conditions met: {n_pass}/{len(conds)}")

verdict = "MARGINAL" if n_pass >= 10 and conds["c3_exposure_ge_3_regimes"] \
    and conds["c4_gb_anchor_loads"] else "FAIL"
out["conditions"] = {k: bool(v) for k, v in conds.items()}
out["n_pass"] = int(n_pass)
out["n_conditions"] = len(conds)
out["registry"] = dict(events=named_total, dated=dated_total,
                       jurisdictions=int(reg["jurisdiction"].nunique()))
out["verdict"] = verdict
print(f"\nSTAGE-0 VERDICT: {verdict}")
print("(Thin points are named in STAGE0.md; MARGINAL means the design exists "
      "in the data with named gaps, not that every arm is complete.)")

with open(RES / "stage0.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print(f"Written: {RES / 'stage0.json'}")
