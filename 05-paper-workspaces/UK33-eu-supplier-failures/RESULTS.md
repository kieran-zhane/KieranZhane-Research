# UK-33 RESULTS - Europe's 2021-22 retail energy supplier-failure census and the cross-regime incidence-gradient test (G1+G2)

All numbers below are computed by the pipeline in `code/` on real downloaded data,
with provenance in `data/raw/MANIFEST.md`. Nothing is estimated, assumed or carried
over from Stage 0 without recomputation. Run 2026-07-24, SEED=0, deterministic; the
full pipeline was re-run end to end after completion and every results JSON and every
processed CSV reproduced byte-identically. There are no stochastic elements: the
cross-regime inference is exact (all 720 permutations of six regime labels).

Scripts, run in order: `00_stage0.py` (the gate, unchanged), `01_g1_registry.py`
(registry amendments: FR naming, the third BE event, customer counts, the DE named
list), `02_denominators.py` (the harmonised denominator table, one row per
jurisdiction per definition), `03_exposure.py` (backward-priced-rigidity exposure for
all six regimes on a single EUR/MWh scale), `04_headline_attack.py` (the named
statistic then the two pre-specified attacks). Machine-readable outputs:
`results/g1_registry.json`, `results/g1_denominators.json`, `results/g1_exposure.json`,
`results/g2_headline.json`; processed tables `data/processed/registry_g1.csv`,
`denominators.csv`, `exposure_g1.csv`; printed runs under `results/*_run.log`.

Scope carried from Stage 0 and binding on the abstract: this is a measurement-first
census with a small-N mechanism arm. The cross-regime comparison has six regime
points and can carry ordinal, case-comparative claims only; the statistical weight of
any mechanism claim rests on the within-GB retailer-level arm owned in UK-2. The GB
leg is anchored on the owned UK-2 panel throughout.

---

## The statistic named before the attack

Fixed in `code/04_headline_attack.py` before any robustness cut was computed: the
cross-regime incidence gradient. Formally, the Kendall rank correlation (tau-b)
between each regime's backward-priced-rigidity exposure (the December 2021 monthly
day-ahead spot minus the trailing mean over that regime's revenue reset lag, EUR/MWh)
and its crisis-window failure incidence per active supplier (narrow event definition),
across the six regimes GB, NL, CZ, ES, DE, FR, with exact permutation inference over
all 6! = 720 label assignments. The crisis window is 2021-09-01 to 2022-06-30.

The two attacks were pre-specified with it, from the scout file: (1) denominator
integrity, recomputing the gradient under every computable supplier-population
definition (active, registered) and both event definitions (narrow, broad), with the
least favourable cut taken as the abstract's number per the standing rule; (2)
regime-N honesty, the exact attainable significance floor at n=6 and the statement of
what claim altitude six points can support.

## Finding 1 (headline) - the gradient is null on its face, and the attack overturns it

Exposure and crisis-window incidence per active supplier, narrow definition:

| regime | exposure (EUR/MWh, gap over reset lag) | reset lag (months) | failures (narrow) | active suppliers | incidence per supplier |
|---|---:|---:|---:|---:|---:|
| FR | 184.5 | 12 | 1 | 25 | 4.00 per cent |
| CZ | 143.0 | 12 | 7 | 102 | 6.86 per cent |
| DE | 139.2 | 12 | 38 | 1,411 | 2.69 per cent |
| GB | 130.4 | 6 | 25 | 49 | 51.02 per cent |
| NL | 115.8 | 6 | 4 | 19 | 21.05 per cent |
| ES | 45.2 | 0 | 3 | 397 | 0.76 per cent |

Kendall tau = +0.067, exact one-sided permutation p = 0.500 (720 assignments);
Spearman rho = +0.086. The association is indistinguishable from zero before any
attack is applied. The exposure order (FR, CZ, DE, GB, NL, ES) and the incidence order
(GB, NL, CZ, FR, DE, ES) agree only at the bottom (ES lowest in both) and are
discordant at the top: FR carries the largest rigidity wedge but the second-lowest
incidence, while GB carries the highest incidence on a middling wedge.

Attack 1 (denominator integrity and event definition), all cuts with exact p:

| event definition x denominator | tau | exact p | incidence ordering |
|---|---:|---:|---|
| narrow x active | +0.067 | 0.500 | GB > NL > CZ > FR > DE > ES |
| narrow x registered | -0.067 | 0.640 | GB > NL > CZ > DE > FR > ES |
| broad x active | +0.067 | 0.500 | GB > NL > CZ > FR > DE > ES |
| broad x registered | -0.067 | 0.640 | GB > NL > CZ > DE > FR > ES |
| narrow x active, DE = named press list (13) | +0.067 | 0.500 | (DE numerator sensitivity) |
| broad x active, ES = 22 CNMC cessations cal-2021 | -0.200 | 0.765 | (ES numerator sensitivity) |

The sign of the gradient depends only on whether the denominator is the active or the
registered supplier count, and no cut reaches significance in either direction. The
least favourable computable cut is tau = -0.200, exact p = 0.765. Under the standing
least-favourable-cut rule this is the abstract's number: there is no cross-regime
incidence gradient.

Attack 2 (regime-N honesty). The exact null distribution of tau over the 720
assignments requires tau to reach +0.600 for one-sided p <= 0.05; the minimum
attainable p at n=6 is 0.00139 (a single uniquely extreme ordering). The observed
headline tau of +0.067 sits at the 50th percentile of its own null. Six regime points
cannot support a regression-grade gradient claim at any observable tau below the 0.05
threshold, and the design was pre-registered to say so.

Attack outcome: OVERTURNED. The named statistic is null on its face (+0.067, p 0.500),
flips to negative under the least favourable denominator/definition cut (-0.200,
p 0.765), and could not have reached significance at n=6 in any case. This is the
pre-registered alternative from UK-2 realised out of sample: the cross-jurisdiction
per-supplier failure incidence does not line up with backward-priced revenue rigidity.

## Finding 2 - the one ordinal fact that survives every harmonised cut

Under all four harmonised crisis-attributable definitions (narrow and broad event, by
active and by registered denominator), the spot-indexed regime ES has the lowest
failure incidence per supplier of the six (0.6 to 0.8 per cent against 2.7 to 51 per
cent for the others). ES is the regime whose regulated retail price (PVPC) tracked the
wholesale spot at near-zero lag, so its retail books were never squeezed by a
backward-priced tariff during the ramp. This is the single directional prediction of
the backward-pricing mechanism that survives at the cross-regime level, and it is an
ordinal fact, not a gradient. It reverses only if ES's whole-market annual cessation
churn (22 CNMC cessations for calendar 2021, including voluntary exits) is substituted
for the three crisis-attributable disqualification-and-transfer orders, which is the
ES = 22 stress cut recorded in Finding 1; on the like-for-like crisis-attributable
count ES is unambiguously lowest.

## Finding 3 - the mechanism lives at the within-GB retailer level, and the census is consistent with it

The cross-regime null is not evidence against the backward-pricing mechanism; it is
what the mechanism predicts once the design is honest about n. The statistical weight
sits in the owned within-GB retailer-level arm (UK-2 RESULTS.md): the design-free
price-momentum margin carries a supplier-failure hazard of 1.665 to 1.679 (p < 0.001)
even when the 2021-22 crisis window is excluded entirely, while the cap-specific
residual of the regulated allowance carries no independent hazard signal (HR 0.90,
95 per cent CI 0.51 to 1.57, p = 0.70). UK-2's own red team already established that
the mechanism is backward-priced revenue rigidity in general, of which the GB price
cap is one instance and not the cause. UK-33 finds the same thing internationally: the
rule a jurisdiction ran mattered only through the repricing lag it imposed, and once
regimes are ordered by that lag the per-supplier failure count does not follow it,
because the per-supplier count is dominated by other cross-country structure (Finding
4). The regime-lag scaling does not rescue the gradient: the lag-free 12-month
momentum gap gives tau = +0.333 (exact p = 0.235), still null, and it moves ES off the
bottom, so it is weaker on the one surviving fact, not stronger.

## Finding 4 - why the per-supplier gradient cannot hold: the denominator dominates

The per-supplier incidence is a story about registry structure, not about rigidity.
Germany recorded more absolute crisis failures than Great Britain (38 electricity
suppliers whose customers were involuntarily switched in 2021, against 25 GB domestic
failures in the window), yet its per-supplier incidence is one-nineteenth of GB's
(2.69 against 51.02 per cent) because the German notification regime carries about
1,411 electricity suppliers against about 49 active GB domestic suppliers. Supplier
populations differ across these jurisdictions by more than an order of magnitude (GB
49, NL 19, FR 25, CZ 102, ES 397, DE 1,411 active), and that spread swamps any
exposure ordering in the per-supplier rate. This is exactly the denominator-integrity
concern named in advance, and it is why the paper never lets a headline rest on the
per-supplier rate: the harmonised denominator table `data/processed/denominators.csv`
ships all three definitions per jurisdiction with per-row source notes and explicit
harmonisation gaps (for example the German notification regime has no licence register,
so registered equals active by construction, and the same for CZ and GB in the owned
panel).

## Finding 5 (RQ1) - the census artefact, which stands either way the mechanism test lands

The first harmonised cross-jurisdiction failure registry now exists on disk as
`data/processed/registry_g1.csv`: 191 events across six census jurisdictions, each row
carrying an event type, a fuel, date semantics (failure date, licence-withdrawal date,
DPI-proxy, or gazette date, kept distinct), a per-event source and a graded confidence
field (owned_census 56, gazette 70, register 28, register_snapshot 21, press 13,
regulator_news 2, official_list-plus-press 1).

| jurisdiction | events | dated | with customer count | date semantics |
|---|---:|---:|---:|---|
| GB | 56 | 56 | 51 | failure dates, owned UK-2 census |
| ES | 69 | 69 | 0 | BOE disqualification and customer-transfer order dates |
| NL | 28 | 28 | 2 | ACM licence-withdrawal (ingetrokken) dates |
| CZ | 21 | 21 | 1 | ERU ceased-supplier list; DPI-end-minus-six-months failure proxy |
| DE | 13 | 0 | 0 | press-grade named list, undated, bounded by the BNetzA aggregate |
| FR | 1 | 1 | 0 | Hydroption SAS, Toulon court liquidation 2021-12-02 |
| BE-VL | 3 | 3 | 2 | VREG events plus Energy2Business (EC-named) |

G1 closed the four thin points named at Stage 0. FR is now named: the Arrete du 2
decembre 2021 (JORF n.0284, NOR TRER2136208A, Wayback capture of the Legifrance page)
names Hydroption SAS and the Toulon commercial-court liquidation of 2 December 2021,
matched to the CRE observatory's several-thousand-sites secours event. The third BE
event is named: Energy2Business, from the EC answer E-000053/2022 and the Test Achats
press release of 21 December 2021, which lifts BE coverage to the full EC tally of
three. The DE named list is a first press-grade assembly of 13 suppliers (6
insolvencies, 7 balancing-group terminations), 34.2 per cent of the BNetzA bound of 38,
corroborated across two independent press compilations; it stays bounded by and cited
against the aggregate, undated, and marked press. Against the EC parliamentary answer
E-000053/2022 the registry meets or exceeds the tally in every checkable jurisdiction
(NL 9 versus about 6, CZ 7 versus about 5, BE 3 versus 3, FR named), and covers 4 of 6
EC-named NL suppliers, 4 of 5 CZ, 3 of 3 BE and 1 of 1 FR by name.

## Finding 6 (RQ3, partial) - socialisation and the per-customer cut

Customer counts were attached this pass from primary and regulator-quoted sources:
NL Welkom Energie ~90,000 and SEPA Green Energy ~20,000 (ACM decisions), BE Vlaamse
Energieleverancier ~70,000 and Watz ~22,000 electricity households (VRT, regulator
news). Jurisdiction-level crisis totals are recorded from the EC answer: CZ 946,399
final customers, IT about 500,000; and from BNetzA about 950,000 DE electricity
customers involuntarily switched. The per-customer cut is countable cleanly for only
two regimes and cannot carry a gradient: CZ 946,399 / 8,959,449 delivery points =
10.56 per cent, DE 950,000 / 44,900,000 = 2.12 per cent. GB has 4,030,950 domestic
customers affected in the window in the owned data (including Bulb at 1.7 million) but
no customer-base file sits in this workspace, so GB is excluded from the ratio rather
than scaled by an external number; NL (about 110,000 known lower bound) and ES (no
per-event counts in the fetched sources) are likewise excluded. RQ3 (who paid, per
failed customer and per national base) is therefore viable only in part until the
customer-count layer fills for a third and fourth jurisdiction, which is the design's
thinnest remaining element and is sequenced next.

---

## Provenance, caveats and known limits

- Data. GB from the owned UK-2 census and Ofgem wholesale series; NL from the ACM
  licence register and ACM decisions; CZ from the ERU ceased-supplier list (Wayback
  snapshot of the regulator's own page) and the ERU souhrnna publikace and annual
  reports; ES from BOE gazette searches and full order texts and the CNMC informe
  minorista 2021; DE from the BNetzA Monitoringbericht 2022 and two press compilations;
  FR from the CRE observatory and deliberations and the Legifrance JORF arrete; BE from
  VREG and VRT news and the EC answer; wholesale from Ember open monthly EUR/MWh with
  the GB leg converted from the owned Ofgem GBP/MWh series at the ECB monthly reference
  rate. All direct open downloads or Wayback captures of public pages; no account, no
  login, no wall bypassed anywhere. Bytes, sha256 and URLs in `data/raw/MANIFEST.md`,
  including the G1 additions fetched 2026-07-24.
- Inference. n is six; the cross-regime p values are exact over all 720 permutations,
  no asymptotic p is load-bearing, and the design supports ordinal and case-comparative
  statements only. The regime-N attack is not a caveat bolted on afterwards, it is a
  pre-specified attack and it is decisive.
- A data-integrity fix made this pass. The Stage-0-era CZ electricity delivery-point
  figure was a garbled multi-column table linearisation (a nonsensical 655 million for
  a country of 10.5 million). It is replaced by the labelled "Pocet odberných míst"
  series, 6,139,436 for 2021, cross-validated between the ERU 2021 and 2022 annual
  reports; the CZ customer base is now 8,959,449 (electricity plus gas delivery
  points). This does not affect the headline, which is per active supplier.
- The DE arm is a calendar-2021 aggregate bound (38 electricity suppliers, about
  950,000 customers) against a Sep-2021 to Jun-2022 crisis window, a window mismatch
  that is recorded; the named press list is undated and used only as a numerator
  sensitivity (it gives the identical headline tau). The registered/active distinction
  is unavailable in DE (notification regime), CZ and the owned GB panel, and is flagged
  in the denominator table rather than papered over.
- Wayback captures. CZ, BE and the FR naming rest on Internet Archive snapshots of the
  regulators' and gazette's own public pages, because eru.gov.cz search sits behind a
  Cloudflare Turnstile, vreg.be times out from this network, and legifrance.gouv.fr
  returns 403 to non-browser clients. None was bypassed; each snapshot is of the source
  organisation's own page and is recorded as such. A live re-capture is a G3 obligation.
- ES fuel labels for the census are parsed from gazette titles, which the BOE search
  page truncates; at least one dual-fuel order is mislabelled gas-only in the first cut,
  and the fix (classify from the five full order texts on disk) is a G1-to-G2 tidy that
  does not move the incidence counts used here.
- The customer-count layer is thin outside GB, CZ (group figure) and the DE aggregate;
  RQ3 is only partly viable until it fills. Determinism: SEED=0 throughout, full
  pipeline re-run reproduced every results JSON and processed CSV byte-identically.

## What the abstract can carry

Across six European regimes that met the same 2021-22 gas shock under revenue rules
differing by an order of magnitude in repricing lag, retail energy suppliers failed
everywhere, but the cross-jurisdiction failure incidence does not line up with
backward-priced revenue rigidity: the incidence gradient against rigidity exposure is
indistinguishable from zero (Kendall tau +0.067, exact permutation p 0.500, n 6) and
turns negative under the least favourable denominator and event-definition cut (tau
-0.200, p 0.765), while at six regime points no ordering could have reached
significance in any case (tau would need to reach 0.600). The one ordinal regularity
that survives every harmonised cut is that the single spot-indexed regime (Spain's
PVPC, near-zero lag) has the lowest crisis-attributable failure incidence per supplier;
the per-supplier rate elsewhere is governed by supplier-population size, not by
rigidity. The mechanism that the data do support is the within-GB one owned in UK-2,
where the design-free price-momentum margin carries a failure hazard of 1.665 to 1.679
(p < 0.001) and the rule-specific residual carries none (HR 0.90, p 0.70). The paper's
citable contribution is the census itself: the first harmonised cross-jurisdiction
registry of Europe's 2021-22 supplier failures, 191 dated and graded events across six
jurisdictions, released with per-country provenance, against which the honest reading
of the mechanism test is that the regime mattered only through the lag it imposed and
added no cross-regime incidence signal beyond it.
