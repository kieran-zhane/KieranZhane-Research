"""A3 against C3. Confound: the misdating is one dating rule's artefact.

Registered condition: m = registers among the four with monthly pre-event
history in which all three dating rules date the documented event to within one
period for every attributed candidate field. OVERTURNED if m >= 3; WEAKENED if
m = 2; SURVIVES if m <= 1.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

MONTHS = {m: i + 1 for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july",
     "august", "september", "october", "november", "december"])}


def rule_a(periods, share):
    for i, p in enumerate(periods):
        if share[i] >= 0.01:
            return i
    return None


def rule_b(periods, share):
    d = np.abs(np.diff(share))
    return int(np.argmax(d)) + 1 if len(d) else None


def rule_c(periods, share):
    f, k = lib.supf(share)
    return k


def date_field(periods, share):
    return {"R-a": rule_a(periods, share), "R-b": rule_b(periods, share),
            "R-c": rule_c(periods, share)}


def attack(panels):
    per_reg = {}
    for reg, P in panels.items():
        periods = P["periods"]
        tot = P["total"]
        idx = {p: i for i, p in enumerate(periods)}
        shares = {}
        for f, d in P["pop"].items():
            s = np.array([(d.get(p, 0) / tot[p]) if tot[p] else 0.0 for p in periods])
            shares[f] = s
        candidates = {f for f, s in shares.items() if s.max() >= 0.01}
        ev_res, all_pass, tested = [], True, 0
        for ev in P["events"]:
            e_i = idx.get(ev["date"])
            if e_i is None:
                continue
            for f in ev["fields"]:
                if f not in candidates:
                    continue
                tested += 1
                dts = date_field(periods, shares[f])
                ok = all(v is not None and abs(v - e_i) <= 1 for v in dts.values())
                all_pass &= ok
                ev_res.append({"event": ev["date"], "field": f, "passes": ok,
                               "dated": {k: (periods[v] if v is not None else None)
                                         for k, v in dts.items()}})
        per_reg[reg] = {"n_candidates": len(candidates), "n_tested": tested,
                        "passes": bool(all_pass and tested > 0),
                        "power": tested > 0, "fields": ev_res}
    powered = [r for r, v in per_reg.items() if v["power"]]
    m = sum(1 for r in powered if per_reg[r]["passes"])
    if m >= 3:
        v = lib.OVERTURNED
    elif m == 2:
        v = lib.WEAKENED
    else:
        v = lib.SURVIVES
    return v, {"m": m, "registers_with_power": powered, "per_register": per_reg}


# ------------------------------------------------------------------- controls
def synth(kind):
    panels = {}
    n, ev_i = 120, 60
    periods = [lib.month_add("2010-01", i) for i in range(n)]
    for r in range(4):
        pop, tot = {}, {p: 100000 for p in periods}
        evf = [f"born_{r}_{j}" for j in range(3)]
        for f in evf:
            if kind == "false":
                s = np.where(np.arange(n) >= ev_i, 0.9, 0.0)
            else:
                s = np.where(np.arange(n) >= ev_i - 24, 0.9, 0.0)
            pop[f] = {p: int(100000 * s[i]) for i, p in enumerate(periods)}
        for j in range(5):
            pop[f"flat_{r}_{j}"] = {p: 50000 for p in periods}
        if kind == "true":
            s = np.where(np.arange(n) >= ev_i + 18, 0.6, 0.2)
            pop[f"unrelated_{r}"] = {p: int(100000 * s[i]) for i, p in enumerate(periods)}
        panels[f"reg{r}"] = {"periods": periods, "total": tot, "pop": pop,
                             "events": [{"date": periods[ev_i], "fields": evf}]}
    return panels


cf_v, cf_d = attack(synth("false"))
ct_v, ct_d = attack(synth("true"))
print("controls:", cf_v, "m=", cf_d["m"], "|", ct_v, "m=", ct_d["m"], flush=True)

# ------------------------------------------------------------------ real data
chron = json.loads((lib.RES / "schema_chronology.json").read_text())["chronology"]


def parse_release_date(text):
    m = re.search(r"Release\s+\d+,\s+([A-Za-z]+)\s+((?:19|20)\d{2})", text)
    if m and m.group(1).lower() in MONTHS:
        return f"{m.group(2)}-{MONTHS[m.group(1).lower()]:02d}"
    for w, y in re.findall(r"([A-Za-z]+)\s+((?:19|20)\d{2})", text):
        if w.lower() in MONTHS:
            return f"{y}-{MONTHS[w.lower()]:02d}"
    m = re.search(r"((?:19|20)\d{2})-(\d{2})", text)
    return f"{m.group(1)}-{m.group(2)}" if m else None


panels = {}
# certificate register
epc = json.loads((lib.RES / "v2_prep_epc.json").read_text())
epc_events = [{"date": parse_release_date(e["event"]), "fields": e.get("fields", [])}
              for e in chron["uk_epc"]["events"]]
panels["certificate"] = {"periods": epc["months"], "total": epc["certificates_by_month"],
                         "pop": epc["populated_by_month"], "events": epc_events}
# mortgage-performance register
fr = json.loads((lib.RES / "v2_prep_freddie.json").read_text())
fr_periods = [f"{m[:4]}-{m[4:]}" for m in fr["months"]
              if len(m) == 6 and 199901 <= int(m) <= 202612]
fr_tot = {f"{m[:4]}-{m[4:]}": v for m, v in fr["loan_months_by_month"].items()}
fr_pop = {c: {f"{m[:4]}-{m[4:]}": v for m, v in d.items()}
          for c, d in fr["populated_by_month"].items()}
fr_events = [{"date": parse_release_date(e["event"]), "fields": e.get("fields", [])}
             for e in chron["freddie_sflld"]["events"]]
panels["mortgage_performance"] = {"periods": fr_periods, "total": fr_tot,
                                  "pop": fr_pop, "events": fr_events}
# French register, pooled by exact name over the three published generations
dpe = json.loads((lib.RES / "v2_prep_dpe.json").read_text())
DS = list(dpe["spans"])
fr_m = sorted({m for ds in DS for m in dpe["totals_by_month"][ds]})
tot_fr = {m: sum(dpe["totals_by_month"][ds].get(m, 0) for ds in DS) for m in fr_m}
fr_m = [m for m in fr_m if tot_fr[m] > 0]
allf = sorted({f for ds in DS for f in dpe["populated_by_month"][ds]})
pop_fr = {f: {m: sum(dpe["populated_by_month"][ds].get(f, {}).get(m, 0) for ds in DS)
              for m in fr_m} for f in allf}
old_schema = set(dpe["schema_fields"]["dpe-france"])
new_only = [f for f in allf if f not in old_schema]
dpe_date = parse_release_date(chron["fr_dpe"]["events"][0]["event"]) or "2021-07"
# Dutch register
nl = json.loads((lib.RES / "v2_prep_nl.json").read_text())
nl_date = parse_release_date(chron["nl_ep_online"]["events"][0]["event"]) or "2021-01"
fam = nl["family_populated"]
ftot = nl["family_totals"]
# Attribution by the in-register method stamp, not by the population history:
# born = absent under the old method and general under the new; retired = the
# converse. This reproduces the chronology's "ten fields born and two retired".
nl_born = [c for c in nl["columns"]
           if fam[c]["old"] / ftot["old"] <= 0.01
           and fam[c]["new"] / ftot["new"] >= 0.50]
nl_retired = [c for c in nl["columns"]
              if fam[c]["new"] / ftot["new"] <= 0.01
              and fam[c]["old"] / ftot["old"] >= 0.10]

readings = {}
for label, dpe_fields, nl_fields in (
        ("inclusive", new_only, nl_born + nl_retired),
        ("born_only", ["surface_habitable_logement"], nl_born)):
    p = dict(panels)
    p["french"] = {"periods": fr_m, "total": tot_fr, "pop": pop_fr,
                   "events": [{"date": dpe_date, "fields": dpe_fields}]}
    p["dutch"] = {"periods": nl["months"], "total": nl["certificates_by_month"],
                  "pop": nl["populated_by_month"],
                  "events": [{"date": nl_date, "fields": nl_fields}]}
    readings[label] = attack(p)

# The register admits both attributions; the binding verdict is the reading
# least favourable to the claim, that is the larger m.
best = max(readings, key=lambda k: readings[k][1]["m"])
real_v, real_d = readings[best]
real_d["binding_reading"] = best
real_d["m_by_reading"] = {k: v[1]["m"] for k, v in readings.items()}
real_d["verdict_by_reading"] = {k: v[0] for k, v in readings.items()}
real_d["event_dates_parsed"] = {
    "certificate": [e["date"] for e in epc_events],
    "mortgage_performance": [e["date"] for e in fr_events],
    "french": dpe_date, "dutch": nl_date}
real_d["attribution_sets"] = {"french_inclusive_n": len(new_only),
                              "dutch_born_n": len(nl_born),
                              "dutch_retired_n": len(nl_retired)}
real_d["hmda_scored"] = "no_power (two annual points, excluded from the denominator)"
lib.report("A3", "C3", cf_v, ct_v, real_d, real_v,
           {"control_false": {"m": cf_d["m"]}, "control_true": {"m": ct_d["m"]},
            "other_reading": {k: readings[k][1]["per_register"] for k in readings
                              if k != best}})
