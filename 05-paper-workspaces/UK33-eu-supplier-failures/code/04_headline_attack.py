# UK33 G2: the named headline statistic, computed and then attacked. SEED=0.
#
# STATUS (2026-08-12): v1 pipeline stage, SUPERSEDED by the v2 adversarial
# round (attacks/ATTACK-REGISTER-V2.md, attacks/V2-RUN.md, code/v2/). The v2
# round OVERTURNED the decisive-null framing this stage printed (register U1,
# U2) and WITHDREW the imported UK-2 hazard figures (D3) and the per-customer
# socialisation comparison (D5). The computations below are retained for
# provenance; the withdrawn framings have been removed from its printed and
# serialised output and must not be reinstated. The current results record is
# results/v2_results.json.
#
# THE STATISTIC NAMED BEFORE THE ATTACK (fixed here, before any robustness
# cut was computed): the cross-regime incidence gradient - the Kendall rank
# correlation between each regime's backward-priced-rigidity exposure
# (December 2021 momentum gap over the regime's revenue reset lag, EUR/MWh,
# from 03_exposure.py) and its crisis-window failure incidence per active
# supplier (narrow event definition, active-supplier denominator), across the
# six regimes GB, NL, CZ, ES, DE, FR, with EXACT permutation inference
# (all 720 assignments).
#
# Pre-specified attacks (from the scout file, named before the build):
#   Attack 1 - denominator integrity: recompute the gradient under every
#     computable denominator definition (active, registered, per-customer) and
#     both event definitions (narrow, broad); the least favourable cut is the
#     abstract's number (v1 standing rule, WITHDRAWN at v2: U2 shows a
#     least-favourable minimum against a null claim is a monotone selection
#     identity; superseded by the v2 most-favourable search in a3_gridmax.py).
#   Attack 2 - regime-N honesty: exact attainable significance floor at n=6,
#     the tau threshold for p<=0.05, and the statement of what claim altitude
#     the design supports; the within-GB retailer-level arm (UK-2, owned)
#     carries the statistical weight.

import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

np.random.seed(0)

WS = Path(__file__).resolve().parents[1]
PROC = WS / "data" / "processed"
RES = WS / "results"
UK2 = WS.parent / "UK02-supplier-failure"

print("=" * 78)
print("UK33 G2: the incidence gradient, then the attack")
print("=" * 78)

reg = pd.read_csv(PROC / "registry_g1.csv")
den = pd.read_csv(PROC / "denominators.csv")
exp = pd.read_csv(PROC / "exposure_g1.csv").set_index("jurisdiction")
gbf = pd.read_csv(UK2 / "data" / "raw" / "supplier_failures.csv")

W0, W1 = "2021-09-01", "2022-06-30"
print(f"Crisis window: {W0} .. {W1}")

# ---------------------------------------------------- numerators ------------
print("\n--- Numerators (failure counts in window) ---")
gbw = gbf[(gbf["failure_date"] >= W0) & (gbf["failure_date"] <= W1)
          & (gbf["domestic_supplier"] == True)]  # noqa: E712
gb_narrow = int(len(gbw))          # all are SoLR or SAR events by construction
gb_types = gbw["failure_type"].value_counts().to_dict()
print(f"GB: {gb_narrow} domestic failures in window (types: {gb_types})")

nl_w = reg[(reg["jurisdiction"] == "NL") & reg["event_date"].notna()
           & (reg["event_date"] >= W0) & (reg["event_date"] <= W1)]
nl_broad = int(len(nl_w))
ec_nl = ["Naked Energy", "Fenor", "SEPA", "Anode", "Welkom", "EnergyXS"]
nl_narrow = int(sum(any(e.lower() in s.lower() for e in ec_nl)
                    for s in nl_w["supplier"]))
print(f"NL: broad {nl_broad} (ACM withdrawals in window); narrow {nl_narrow} "
      f"(window withdrawals matching the EC-named bankruptcy cohort)")

cz_all = reg[reg["jurisdiction"] == "CZ"]
cz_narrow = int((cz_all["date_semantics"] == "DPI end minus 6 months").sum())
cz_w = cz_all[cz_all["event_date"].notna() & (cz_all["event_date"] >= W0)
              & (cz_all["event_date"] <= W1)]
cz_broad = int(len(cz_w))
print(f"CZ: narrow {cz_narrow} (suppliers whose customers passed through "
      f"DPI); broad {cz_broad} (all dated cessations in window)")

es_w = reg[(reg["jurisdiction"] == "ES") & reg["event_date"].notna()
           & (reg["event_date"] >= W0) & (reg["event_date"] <= W1)]
es_narrow = int(len(es_w))
print(f"ES: narrow=broad {es_narrow} (BOE disqualification-and-transfer "
      f"orders in window: "
      f"{', '.join(es_w['supplier'].str.split(',').str[0])})")

de_official = 38
de_named = int((reg["jurisdiction"] == "DE").sum())
print(f"DE: official bound {de_official} (BNetzA: electricity suppliers "
      f"whose customers were involuntarily switched, calendar 2021 - window "
      f"mismatch recorded); named press list {de_named} (sensitivity)")

fr_n = 1
print("FR: 1 (Hydroption SAS, liquidation 2021-12-02)")

num = pd.DataFrame({
    "narrow": dict(GB=gb_narrow, NL=nl_narrow, CZ=cz_narrow, ES=es_narrow,
                   DE=de_official, FR=fr_n),
    "broad": dict(GB=gb_narrow, NL=nl_broad, CZ=cz_broad, ES=es_narrow,
                  DE=de_official, FR=fr_n),
})
print("\nNumerator table:")
print(num.to_string())

# ---------------------------------------------------- denominators ----------
d_active = den[den["definition"] == "active"].set_index("jurisdiction")["value"]
d_reg = den[den["definition"] == "registered"].set_index("jurisdiction")["value"]
d_cust = den[den["definition"] == "custbase"].set_index("jurisdiction")["value"]

JURS = ["GB", "NL", "CZ", "ES", "DE", "FR"]
expo = exp.loc[JURS, "momentum_gap_lag"]
expo12 = exp.loc[JURS, "momentum_gap_12m"]


def exact_tau(x, y):
    """Kendall tau-b plus exact one-sided permutation p over all 6! = 720
    label assignments (H1: positive association)."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    t_obs = stats.kendalltau(x, y).statistic
    n_ge = 0
    n_tot = 0
    for perm in itertools.permutations(range(len(y))):
        t = stats.kendalltau(x, y[list(perm)]).statistic
        n_ge += (t >= t_obs - 1e-12)
        n_tot += 1
    return float(t_obs), n_ge / n_tot


# ------------------------------------------------- THE HEADLINE -------------
print("\n" + "=" * 78)
print("THE HEADLINE (named before the attack): Kendall tau between exposure")
print("(momentum gap over regime lag, EUR/MWh) and crisis failure incidence")
print("per ACTIVE supplier, NARROW event definition, n=6, exact permutation p")
print("=" * 78)
inc_head = (num["narrow"] / d_active[JURS]).astype(float)
table = pd.DataFrame({"exposure_eur_mwh": expo.round(1),
                      "failures_narrow": num["narrow"],
                      "active_suppliers": d_active[JURS].astype(int),
                      "incidence_pct": (100 * inc_head).round(2)})
print(table.to_string())
tau_h, p_h = exact_tau(expo.values, inc_head.values)
rho = stats.spearmanr(expo.values, inc_head.values)
print(f"\nHEADLINE: Kendall tau = {tau_h:+.3f}, exact one-sided p = {p_h:.3f} "
      f"(720 permutations); Spearman rho = {rho.statistic:+.3f}")

# ------------------------------------------------- ATTACK 1 -----------------
print("\n" + "=" * 78)
print("ATTACK 1: denominator integrity (and event definition)")
print("=" * 78)
variants = {}
for ndef in ["narrow", "broad"]:
    for dname, dser in [("active", d_active), ("registered", d_reg)]:
        inc = (num[ndef] / dser[JURS]).astype(float)
        tau, p = exact_tau(expo.values, inc.values)
        order = " > ".join(inc.sort_values(ascending=False).index)
        variants[f"{ndef}/{dname}"] = dict(
            tau=round(tau, 3), p_exact=round(p, 4), ordering=order,
            incidence_pct={j: round(100 * v, 2) for j, v in inc.items()})
        print(f"{ndef:6s} x {dname:10s}: tau {tau:+.3f}, p {p:.3f}   "
              f"incidence order: {order}")

# DE numerator sensitivity (named press list instead of the official bound)
num_de = num["narrow"].copy()
num_de["DE"] = de_named
inc_de = (num_de / d_active[JURS]).astype(float)
tau_de, p_de = exact_tau(expo.values, inc_de.values)
variants["narrow/active, DE=named13"] = dict(tau=round(tau_de, 3),
                                             p_exact=round(p_de, 4))
print(f"DE numerator = named press list ({de_named}): tau {tau_de:+.3f}, "
      f"p {p_de:.3f}")

# ES numerator sensitivity: CNMC whole-market cessations calendar 2021
num_es = num["broad"].copy()
num_es["ES"] = 22
inc_es = (num_es / d_active[JURS]).astype(float)
tau_es, p_es = exact_tau(expo.values, inc_es.values)
variants["broad/active, ES=22 ceses cal-2021"] = dict(tau=round(tau_es, 3),
                                                      p_exact=round(p_es, 4))
print(f"ES numerator = CNMC 22 cessations (calendar 2021, incl voluntary): "
      f"tau {tau_es:+.3f}, p {p_es:.3f}")

# per-customer cut (countable regimes only)
print("\nPer-customer cut (customers affected / customer base):")
cz_aff = 946_399           # EC answer, electricity+gas final customers
de_aff = 950_000           # BNetzA, electricity customers involuntarily switched
fr_aff_hi = 10_000         # CRE 'plusieurs milliers de sites', upper bracket
percust = {}
for j, aff in [("CZ", cz_aff), ("DE", de_aff), ("FR", fr_aff_hi)]:
    if j in d_cust.index:
        share = 100 * aff / d_cust[j]
        percust[j] = round(share, 3)
        print(f"  {j}: {aff:,} / {int(d_cust[j]):,} = {share:.2f} per cent"
              + ("  (upper bracket of 'several thousand')" if j == "FR" else ""))
gb_aff = int(gbw["customers_domestic_approx"].sum())
print(f"  GB: {gb_aff:,} domestic customers affected in window (owned UK-2 "
      f"sum, includes Bulb 1.7m) - no customer-base file on disk, so GB is "
      f"EXCLUDED from this cut rather than scaled by an external number")
print(f"  NL: 110,000 known lower bound (Welkom 90k + SEPA 20k) - base not "
      f"on disk, excluded; ES: no per-event counts exist in the fetched "
      f"sources, excluded")
if all(j in percust for j in ["CZ", "DE", "FR"]):
    sub = ["CZ", "DE", "FR"]
    tau_pc = stats.kendalltau(expo[sub].values,
                              [percust[j] for j in sub]).statistic
    print(f"  tau on the 3 countable regimes: {tau_pc:+.3f} (exposure order "
          f"FR>CZ>DE vs incidence order CZ>DE>FR) - the per-customer cut is "
          f"countable for only 3 of 6 regimes and cannot carry a gradient")
    variants["per-customer (3 regimes)"] = dict(
        tau=round(float(tau_pc), 3), p_exact=None, shares_pct=percust)

least = min((v for v in variants.values() if v.get("p_exact") is not None),
            key=lambda v: v["tau"])
# WITHDRAWN framing at v2 (U2): the minimum over cuts against a null claim is
# a monotone selection identity and is NOT licensed as an abstract number.
print(f"\nMinimum over the computed cuts (v1 rule, withdrawn at v2 - U2; "
      f"superseded by the v2 most-favourable search): "
      f"tau {least['tau']:+.3f}, p {least['p_exact']}")

# ------------------------------------------------- ATTACK 2 -----------------
print("\n" + "=" * 78)
print("ATTACK 2: regime-N honesty (n=6)")
print("=" * 78)
# exact null distribution of tau under random assignment
taus = []
y = inc_head.values
for perm in itertools.permutations(range(6)):
    taus.append(stats.kendalltau(expo.values, y[list(perm)]).statistic)
taus = np.array(taus)
thr = np.quantile(taus, 0.95)
min_p = 1 / 720
print(f"Exact null over 720 assignments: tau must reach {thr:.3f} for "
      f"one-sided p <= 0.05; the p-floor over untied labels is "
      f"{min_p:.5f} (a uniquely extreme ordering). Superseded at v2: the "
      f"exposure ties (three reset-lag groups) make the attainable floor "
      f"0.01667, see attacks/V2-RUN.md A4.")
print(f"Observed headline tau {tau_h:+.3f} sits at the "
      f"{100 * (taus < tau_h - 1e-12).mean():.0f}th percentile of its own "
      f"null.")
print("Consequence (pre-specified): with six regime points the cross-regime "
      "arm supports ordinal, case-comparative statements only; regression-"
      "grade claims are unattainable at any observable tau below the 0.05 "
      "threshold. The antecedent UK-2 retailer-level hazard estimates are "
      "cited in that workspace and are NOT imported here: D3 withdrawn at "
      "v2 (cite, do not claim).")

# post-hoc diagnostics (labelled, not headline)
sub5 = [j for j in JURS if j != "FR"]
tau_nofr, _ = exact_tau(expo[sub5].values, inc_head[sub5].values)
print(f"\nPost-hoc (labelled, not a headline): tau excluding FR = "
      f"{tau_nofr:+.3f} on 5 regimes - FR is the single largest discordance "
      f"(highest exposure, second-lowest incidence); its rigidity is borne "
      f"by the state incumbent under the frozen TRV plus bouclier, with "
      f"ex-post compensation, not by the competitive fringe.")
tau12, p12 = exact_tau(expo12.values, inc_head.values)
print(f"Lag-free check: tau against the common 12-month momentum gap "
      f"(no regime-lag scaling) = {tau12:+.3f} (p {p12:.3f}) - the regime-"
      f"lag scaling does not rescue the gradient.")
es_last = all("ES" == pd.Series(v["incidence_pct"]).idxmin()
              for v in variants.values() if "incidence_pct" in v)
print(f"Ordinal fact that survives every cut: ES (spot-indexed PVPC, "
      f"near-zero lag) has the lowest incidence in every variant: {es_last}")

# ------------------------------------------------- verdict + write ----------
sig_any = any(v.get("p_exact") is not None and v["p_exact"] <= 0.05
              for v in variants.values())
outcome = "OVERTURNED" if (least["tau"] <= 0.1 or not sig_any) else \
    ("WEAKENED" if least["tau"] < tau_h - 0.2 else "SURVIVES")
print("\n" + "=" * 78)
print(f"ATTACK OUTCOME on the named headline: {outcome}")
print("=" * 78)

out = dict(
    run_date="2026-07-24",
    window=[W0, W1],
    headline=dict(
        statistic=("Kendall tau between backward-priced-rigidity exposure "
                   "(Dec 2021 momentum gap over regime reset lag, EUR/MWh) "
                   "and crisis-window failure incidence per active supplier "
                   "(narrow definition), six regimes, exact permutation p"),
        tau=round(tau_h, 3), p_exact=round(p_h, 4),
        spearman=round(float(rho.statistic), 3),
        table=table.reset_index().rename(columns={"index": "jurisdiction"})
        .to_dict("records")),
    numerators=num.to_dict(),
    attack1_denominator_integrity=variants,
    least_favourable=dict(tau=least["tau"], p_exact=least["p_exact"]),
    attack2_regime_N=dict(
        tau_for_p05=round(float(thr), 3), min_attainable_p=round(min_p, 5),
        per_customer_shares_pct=percust,
        gb_affected_window=gb_aff,
        uk2_within_gb_arm=("imported UK-2 hazard figures removed: D3 "
                           "withdrawn at v2 (cite UK-2, do not claim); see "
                           "attacks/V2-RUN.md")),
    posthoc=dict(tau_excluding_FR=round(tau_nofr, 3),
                 tau_lagfree_12m=round(tau12, 3),
                 es_lowest_in_every_cut=bool(es_last)),
    attack_outcome=outcome,
)
with open(RES / "g2_headline.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print(f"Written: {RES / 'g2_headline.json'}")
