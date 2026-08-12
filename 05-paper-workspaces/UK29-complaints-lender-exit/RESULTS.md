# UK-29 RESULTS - complaints and lender exit in UK consumer credit (G2)

All numbers below are computed by the pipeline in `code/` on the real downloaded FCA
firm-level complaints workbooks (27 half-years) and FOS business-level complaints workbooks
(32 half-years), about 12.9 MB, provenance in `DATA-MANIFEST.md`. Nothing is estimated,
assumed or carried over from Stage 0.

Scripts, all SEED=0 and deterministic, run in order: `01_panel.py` (6.6s, panel assembly
with exposure and uphold harmonisation), `02_headline.py` (11.9s, the named statistic),
`03_attack.py` (11.4s, the two-confound attack), `04_support.py` (1.1s, supporting
findings), and, following the review round, `9x_redteam_fixes.py` (8.1s, every
recomputation mandated by the referees and the adversarial verifier). Machine-readable
outputs: `results/panel.json`, `results/headline.json`, `results/attack.json`,
`results/support.json`, `results/redteam_fixes.json`. All JSON outputs are byte-identical
across consecutive re-runs. The Red-team corrections section at the end of this file is
the authoritative record of what the review round changed.

Analysis panel: 2,647 firm-period rows on 315 consumer-credit firms over 20 reporting
periods, 2016 H1 to 2025 H2 (2,668 raw rows; 21 same-firm-same-period rows aggregated).
Every row carries its own reporting-window length: 2,506 windows parse directly, 141 come
from the frequency label and none fall back to the default; 94 rows are twelve-month
returns and 26 are other non-six-month lengths, and all volumes are converted to a
six-month-equivalent intensity before use (the Stage-0 C7 exposure rule). The uphold rate
is harmonised across vintages: 2,627 of 2,647 rows carry a rate, 2,102 published as a
fraction and 525 derived as upheld counts over closed complaints in the count-form
vintages (2021 H2, 2022 H1, 2022 H2, 2023 H2); two further fraction-labelled rows lose
the rate at same-firm-same-period aggregation (corrected at review: an earlier draft said
2,104 + 525, which does not sum to 2,627); zero harmonised values fall outside [0,1].
The FCA per-1,000-accounts context metric joins to 585 rows (22.1 per cent, 67 firms). The
FOS name join attaches ombudsman Banking and Credit new cases to 1,432 rows and the
ombudsman uphold rate to 1,246 rows.

---

## Exit, defined verifiably

An exit event is one of the 13 named lender failures fixed in the Stage-0 roster
(`code/uk29lib.py`, FAILED_LENDERS), each a matter of public record dated at year
granularity: administration or liquidation filings at Companies House and Gazette notices
(Wonga 2018; CashEuroNet 2019; CURO Transatlantic 2019; Instant Cash Loans 2019, CVA and
wind-down; Elevate Credit International 2020; MYJAR 2020; Morses Club 2023), scheme of
arrangement and closure of the home-collected credit division (Provident Personal Credit
2021; Greenwood Personal Credit 2021), announced managed wind-down (Amigo 2023), and
cessation or authorisation lapse (Active Securities 2022; Oakam 2023; Bamboo 2025).
Greenwood never appears on the FCA Consumer Credit sheet, so 12 of the 13 are usable
events. Half-year-precise exit dating requires the FCA Register layer, which remains a
user-side unblock; this pipeline therefore uses year granularity only and always measures
complaints on returns whose reporting window ends strictly before the exit year, which is
the conservative direction for the reverse-causality attack. Disappearance from the
published panel is NOT used as the exit definition for the headline; it appears only as a
separately labelled proxy arm (Finding 4), because Stage-0 C8 measured 32.4 per cent of
firms disappearing and reappearing through the publication threshold.

## The statistic named before the attack

The abstract-carrying statistic, fixed in `code/02_headline.py` before the attack was run,
was named the verified-exit hazard ratio on complaints intensity: the odds ratio for
verified lender exit per one within-period standard deviation of log exposure-adjusted
complaints volume, from a pooled discrete-time logistic hazard on the FCA consumer-credit
firm-period panel, with the event attached to the firm's last return ending before the
exit year, firm-clustered standard errors, and a within-period label-permutation null
(2,000 seeded draws). At review the label was corrected without changing the estimand:
the manuscript now calls it an odds ratio from a within-period risk-set case-control
design (not a per-period hazard), and the exposure adjustment is stated as
reporting-window length only (six-month-equivalent volume), not a per-account
normalisation. Companions named alongside: the within-period exit-versus-survivor rank statistic
(the probability that an exiting firm outranks a same-period survivor on intensity) and
the top-quintile concentration of exits with a Wilson interval.

## Finding 1 (headline) - complaints intensity leads verified exit, and survives its attack at half strength

On the risk set of 2,634 firm-period rows (314 firms; 13 post-onset exiter rows excluded),
12 events give a positive class rate of 0.46 per cent (Wilson 95 per cent 0.26 to 0.79 per
cent; rows are serially dependent within firms, so the interval is indicative). The
headline: odds ratio 6.50 per one standard deviation of within-period log intensity
(firm-clustered Wald 95 per cent 2.69 to 15.69, p = 3.1e-05; row-level permutation
p = 0.0005 under the add-one convention, no draw of 2,000 reaching the observed
coefficient, null 95th percentile of the absolute coefficient 0.58 against the observed
1.87; firm-level permutation, which reassigns exit identities to distinct firms and
rebuilds the risk set per draw, p = 0.0005, null max 1.10; Firth penalised estimate 6.28,
interval 2.65 to 14.87; firm-cluster bootstrap percentile interval 2.83 to 19.24 on 2,000
resamples, none degenerate). The within-period AUC is 0.846 over 1,698 exiter-survivor
pairs, 1,437 pairs won (permutation p = 0.0005; null median 0.502, 95th percentile 0.640,
maximum 0.769; event-resampling bootstrap 95 per cent interval 0.72 to 0.95). Nine of
twelve exiting lenders sat in the top complaints-intensity quintile of their event period,
75.0 per cent against a 20 per cent base rate (Wilson 46.8 to 91.1 per cent); eight of
twelve sat in the top decile (66.7 per cent, Wilson 39.1 to 86.2 per cent, base 10 per
cent). The Schoenfeld minimum detectable ratio at 12 events is 2.25 (2.33 at the 11-event
cuts), and the headline and every robustness cut below stay above it as POINT estimates;
the strictest cut's interval does not, which the abstract states.

The abstract quotes the strictest PRE-SPECIFIED rung of the timing ladder (Finding 2,
four returns before the last pre-exit-year return, at least 25 months before the exit
year for every event): odds ratio 3.12 (Firth 3.01; firm-clustered 95 per cent interval
1.65 to 5.90; coefficient permutation p = 0.0015) and AUC 0.757 (event bootstrap 0.63 to
0.87; permutation p = 0.004), on 11 events excluding Wonga, whose panel history is
truncated. The abstract prints beside it the lower figures the paper reports elsewhere,
the leave-Amigo-out 2.63 and the envelope cell 1.71 (see the envelope section below);
the earlier description of the rung as the least favourable cut is withdrawn.
The three exits the flag misses at the event period are the quiet deaths: Amigo (percentile
0.768, measured in 2022 H2 after its lending pause), Oakam (0.352) and Bamboo (0.490).
Complaints intensity finds the redress-driven failures; it does not find small lenders
that faded without a complaints wave, and the paper must scope the claim accordingly.

## Finding 2 (attack 1) - reverse causality and wind-down mechanics: the lead survives strict timing, at declining strength

A firm already dying generates complaints (redress campaigns, claims-management activity),
so the timing ladder steps the covariate back h returns before the last pre-exit-year
return, controls being all rows of never-exiting firms. Following the review round every
rung carries a clustered Wald CI, its own coefficient permutation null (2,000 draws,
two-sided, add-one), a Firth penalised estimate, and an event-resampling bootstrap CI for
the AUC (2,000 draws each; AUC permutation one-sided; `results/redteam_fixes.json`
F4_ladder_inference):

| h | events | OR per sd | Firth OR | 95% CI | Wald p | OR perm p | AUC | AUC boot CI | AUC perm p | mean pctl |
|---|---:|---:|---:|---|---:|---:|---:|---|---:|---:|
| 0 | 12 | 6.61 | 6.40 | 2.75-15.90 | 2.5e-05 | 0.0005 | 0.846 | 0.71-0.95 | 0.0005 | 0.847 |
| 1 | 12 | 7.91 | 7.63 | 3.45-18.18 | 1.1e-06 | 0.0005 | 0.862 | 0.75-0.95 | 0.0005 | 0.861 |
| 2 | 12 | 5.43 | 5.27 | 2.88-10.25 | 1.8e-07 | 0.0005 | 0.850 | 0.74-0.94 | 0.0005 | 0.841 |
| 3 | 11 | 4.94 | 4.79 | 2.53-9.65 | 2.9e-06 | 0.0005 | 0.833 | 0.73-0.92 | 0.0005 | 0.821 |
| 4 | 11 | 3.12 | 3.01 | 1.65-5.90 | 4.5e-04 | 0.0015 | 0.757 | 0.63-0.87 | 0.0040 | 0.742 |

(The h=0 case-control figure 6.61 differs from the headline 6.50 only in convention: the
headline risk set keeps exiters' earlier rows as non-events; the same convention gap holds
for the AUC pair counts, 1,698 versus 1,647, with the AUC equal to three decimals.) The
signal peaks one return BEFORE the final pre-exit-year return (7.91 at h=1), because the
final return often already reflects the shrinking book of a lender that has stopped
writing business; the lead is not manufactured by the last observation. The h=3 and h=4
rungs exclude Wonga (three pre-exit returns only); on the balanced 11-firm set observable
at every horizon the ladder runs 6.05, 7.54, 5.33, 4.94, 3.12 (AUC 0.837, 0.856, 0.849,
0.833, 0.757), so the decay is horizon, not composition. At h=4 the exiters still sit at
a mean intensity percentile of 0.742 and the AUC is 0.757 against a permutation null with
95th percentile 0.65 and maximum 0.79: strongly significant, but NOT outside the null's
support, and the h=4 interval's lower half (1.65 to 2.33) sits below the 11-event MDE.
The h=4 calendar lead to the exit-year start is 25 months for six of eleven events, 28
to 32 for three, and 43 and 55 for Active Securities and Oakam; Amigo's h=4 window ends
2020-09, two months before its November 2020 lending-pause announcement but inside its
publicly visible complaints crisis, so the cut predates the EXIT YEAR by design but not
every firm's public distress. Leave-one-event-out at h=4 spans OR 2.63
(drop Amigo; p 4.7e-04, AUC 0.726) to 3.60 (drop Oakam); nothing crosses one or the
10-event MDE of 2.43. Event types matter: administrations plus the CVA alone give h=0 OR
13.8 (7 events) and h=4 OR 2.98 (6 events, a point estimate below that subset's own MDE of
3.14, Wald p 2.8e-03); dropping the three cessation/lapse events gives h=4 OR
4.11 (8 events). The gradient is carried by the insolvency failures. The event-time
profile declines smoothly (mean percentile 0.847 at t0, 0.742 at t-4, 0.658 at t-5 on 7
firms), so this is a persistent elevation, not a terminal spike.

The wind-down mechanics are real, measured, and excluded rather than denied. The
post-onset FCA rows the timing rule drops run up to 1.99 times the event-row intensity
(Instant Cash Loans, whose 180,239-complaint annual return is post-onset here), and the
roster generates 29,517 FOS Banking and Credit new cases in or after the exit year against
94,277 before it. Wonga alone logged 6,876 ombudsman Banking and Credit cases in 2018, its
administration year, matching its entire 2012 to 2017 total, and its 2019 H1 FOS row is
published with no counts at all. Redress claims do chase dead lenders; the headline never
touches those observations. The claims-management PPI channel is separated by construction
and then checked: the exiters' pre-exit FOS complaints are 99.98 per cent Banking and
Credit and 0.01 per cent PPI (14 of 94,292 cases), in half-years when PPI was 52.7 per
cent of all FOS new cases; the FCA Consumer Credit return likewise excludes PPI, which
sits on the main-return insurance sheet. But post-2018 CMC-originated affordability
complaints land in Banking and Credit and cannot be separated from direct complaints on
public data, so the corrected statement is: the surges are affordability and lending
complaints, whoever originated them, not PPI-wave contamination; the information-content
claim is robust to CMC origination, the mechanism gloss is narrowed accordingly.

The companion uphold-rate signal passes the ladder it is run on, h=0 to h=3 (it is not
computed at h=4): exiting firms' firm-reported uphold rate sits 12.8 to 14.0 percentage
points BELOW the period median at each of those horizons (odds ratio per +10pp of 0.69 to
0.72, Wald p 0.024 to 9.7e-05).

Attack 1 outcome, on criteria coded before the run (which condition on h=2 and h=3; h=4
carries the abstract through the standing rule, not the coded verdict): SURVIVES, at
declining strength. The odds ratio halves between h=0 and h=4 (6.61 to 3.12; 6.05 to 3.12
on constant composition), every rung's coefficient and AUC carry permutation p <= 0.004,
and every point estimate stays above its rung's MDE (2.25 at 12 events, 2.33 at 11).
Under the standing rule the abstract quotes the h=4 figures with their intervals.

## Finding 3 (attack 2) - denominator and size: the FCA's own normalisation cannot price the die-off firms, and the signal is not book size

Raw complaint counts track book size, so the design was attacked with the FCA's own
per-1,000-accounts context metric. The decisive computed fact: the metric exists for 0 of
12 event rows and 0 of all 83 exiter pre-exit rows, against 22.9 per cent of control rows.
The FCA publishes no per-account normalisation for the consumer-credit return at all; the
nearest metric (banking and credit cards per 1,000 accounts) covers main-return firms
only, and not one die-off lender ever appears there. A per-account re-estimate of the
headline is therefore impossible on public data, which is itself a finding about the
regulator's disclosure design. Where the metric does exist, the within-period Spearman
correlation between raw intensity and the per-1,000 rate has median 0.056 (range -0.104 to
0.490 over 19 periods), so among covered firms raw volume is nearly uninformative about
per-account complaint pressure; and the per-1,000 rate does not predict the disappearance
proxy in the covered subsample (OR per sd 0.861, p = 0.63, 24 events; an MDE-bounded null,
no detectable effect below hazard ratio 1.77).

Size was then attacked directly, two ways. First, a scale-versus-surge decomposition:
scale is the mean of the firm's PRIOR within-period z-scores (persistent complaints size),
surge is the current deviation from it (12 events, 2,003 rows, both requiring at least two
prior returns). Jointly, scale gives OR 6.79 (p = 2.2e-04) and surge OR 6.32 (p = 3.6e-03);
alone, 4.66 and 3.54; Firth penalised joint fit 6.46 and 6.45, so the three-parameter
model is not a small-sample artefact. The independence reading an earlier draft attached
to this ("both components carry independent signal") is WITHDRAWN on algebra: surge = z
minus scale identically, so the pair spans the same model as z and scale, and the
conditional scale coefficient is the difference of the joint coefficients, OR 1.07 per sd
of persistent scale once the current covariate is in the model. What the decomposition
establishes is the attack's actual criterion: if the headline were book size in disguise,
surge would die in the joint fit; it does not. Case means (scale +0.85, surge +0.28)
locate exiters high on both components without licensing an independence reading. Second, a big-book restriction, comparing exiters only against same-period firms in
the top half of the intensity distribution: 10 of 12 events remain, AUC 0.869 (permutation
p below 0.001, 655 pairs), OR per sd 9.87. Among big complaint books, the dying firms
still stand out; the headline is not "big firms have many complaints".

Attack 2 outcome: SURVIVES on the limbs the data can compute; the per-account limb is
recorded as NOT TESTABLE rather than passed (zero coverage on every treated unit means
no data-generating process could return an adverse verdict, so the limb certifies
nothing). The surviving claim is about complaints intensity relative to the published
consumer-credit market, not about complaints per account, and the paper must say so.

## Finding 4 - the naive panel-wide hazard is upside-down, which vindicates the verified-exit design

Fitting the same hazard on ALL disappearances from the published sheet (165 events on
2,647 rows, positive rate 6.23 per cent, Wilson 5.37 to 7.22 per cent; 11 of the 12
FCA-observable roster lenders are inside the event set) gives OR per sd 0.605
(p = 1.1e-09): LOWER complaints predict disappearance. The raw proxy is dominated by
publication-threshold churn, small books falling out of the published sheet, exactly as
Stage-0 C8 warned. A top-quintile intensity flag has precision 2.95 per cent (Wilson 1.82
to 4.73) against the 6.23 per cent base rate on those labels, an anti-signal. Restricting
to the 50 disappearances with at least 1,000 complaints in the final observed return,
which cannot be threshold churn, the gradient flips to OR 2.32 (p = 1.7e-07), consistent
with the verified arm after label-noise attenuation. A panel-wide hazard on unverified
labels would have reported the opposite sign of the truth; verified exit labels are not a
refinement here but the difference between a result and its inversion. The all-events row
must never be quoted as an exit hazard.

## Finding 5 - the uphold divergence: dying lenders fought their complaints and the ombudsman overruled them

In their last three pre-exit returns, the 12 exiting lenders upheld 25.5 per cent of the
complaints they closed (n = 423,377 closed complaints), against 41.6 per cent for all
other firms in the same periods (n = 5,676,336); the complaint-level Wilson bands an
earlier draft printed are dropped as decorative, since they ignore firm-level clustering
across 12 firms. Row-level medians: exiters 27.2 per cent against comparator ROWS 43.4
per cent (Mann-Whitney p = 2.4e-05); the median of comparator FIRM-level medians is 41.2
per cent, which an earlier draft mislabelled as row-level. At the ombudsman the same firms' Banking and Credit uphold rate runs the
other way: median 56.9 per cent across 110 pre-exit business-periods against 36.1 per
cent for all other businesses in the same periods (n = 2,147, Mann-Whitney p = 3.6e-20).
FOS publishes no resolved-case denominators, so no exact Wilson interval exists there; the
30-case publication floor bounds each business-period's binomial standard error at about
9.1 percentage points, and the 20.8-point median gap stands far outside it. The signature
of the redress-driven death is this divergence: the firm rejects complaints that the
ombudsman then upholds, a quality-adjusted signal that no volume metric carries.

## Finding 6 - nulls and marginal results, with their MDEs

Three results are claimed as null or marginal, each with its detectability bound. The
per-1,000 rate does not predict proxy disappearance in the covered subsample (OR 0.861,
p = 0.63): no detectable effect below hazard ratio 1.77 at 24 events. The uphold-rate
signal survives alone (OR per +10pp 0.714, p = 0.030) but is marginal once intensity is
controlled (0.682, p = 0.078, 12 events): the uphold and volume signals overlap
substantially on 12 events and separating them needs the panel-wide arm with cleaned
labels (the Register layer). The verified arm itself detects nothing below hazard ratio
2.25 at 12 events, so weaker complaint-exit gradients than that are invisible to this
design and are not claimed absent.

---

## Attack outcome

WEAKENED-to-SURVIVES on the coded criteria (`results/attack.json` verdicts: attack 1
SURVIVES, attack 2 SURVIVES, overall SURVIVES), with the honest gloss that the timing
ladder halves the point estimate, from 6.50 at the standard cut to 3.12 on the strictest
pre-specified rung, every pre-specified point estimate above its MDE and every rung
significant under its permutation null, though the strictest rung's interval reaches
below the floor and inside the null's support. The earlier description of 3.12 as the
least favourable cut is WITHDRAWN (V2-ADJUDICATION section 4.1; the paper reports 2.98
on the insolvency-only h = 4 subset, 2.63 with Amigo deleted, and the envelope cell
below): 3.12 is the minimum over the pre-specified ladder rungs h = 0 to 4 only. The
abstract quotes the strictest pre-specified rung, stated as a sample statement, beside
the lower leave-one-out and envelope figures: in this episode an exiting
consumer-credit lender outranked a same-period survivor in 921 of 1,216 pairs (0.76;
bootstrap 0.63 to 0.87; odds ratio 3.12, interval 1.65 to 5.90) using complaints filed
at least two years before the exit year, and in 1,437 of 1,698 pairs (0.85; 6.50,
interval 2.69 to 15.69) using the last return before the exit year.

## Envelope over the derived space (stage 2, code/v2/10_envelope.py)

The shared candidate-space tool derived the pipeline's specification space from its own
source: of seventeen varying constructs across uk29lib.py, 02_headline.py and
03_attack.py, exactly ONE bears on the headline, the horizon h, swept 0 to 5 by the
code's own loops; the exit definition, the intensity normalisation and the risk-set
construction are fixed in code and never swept, so the robustness family is a line and
no product space exists to bound. Evaluating the odds ratio over all six cells (all
admissible, all computable; the five ladder cells reproduce results/attack.json to
1e-6): maximum 7.91 at winning cell D_horizon=1 (12 events, 2,563 rows); minimum 1.71
at winning cell D_horizon=5 (7 events, 2,558 rows; beta 0.5341, cluster SE 0.2872, Wald
p = 0.063, 95 per cent CI 0.97 to 3.00), below the 7-event MDE of 2.88 and with an
interval spanning one. Per-cell ORs 6.61, 7.91, 5.43, 4.94, 3.12, 1.71 at D_horizon =
0..5. Consequence for language: 3.12 is the strictest PRE-SPECIFIED rung, not the
sweep's minimum, and the manuscript now scopes it that way everywhere, printing the
envelope extremes with their winning cells (Section 5.2). Full report in
attacks/ENVELOPE-CHECK.md and code/v2/envelope.json.

## Red-team corrections (post-review, code/9x_redteam_fixes.py)

The review round (two referees, one adversarial verifier, all recomputed before any text
changed) produced the following corrections. Everything below is computed in
`code/9x_redteam_fixes.py` and stored in `results/redteam_fixes.json`; SEED=0, 2,000
draws per Monte Carlo object, add-one p-value convention throughout.

1. The abstract-carrying h=4 statistic now carries its uncertainty everywhere it appears:
   OR 3.12 (deposited beta 1.1392, firm-clustered SE 0.3245), Wald 95 per cent CI 1.65
   to 5.90, Firth 3.01 (CI 1.38 to 6.60), coefficient permutation p = 0.0015, AUC 0.757
   with event-bootstrap CI 0.63 to 0.87 and permutation p = 0.004. The CI's lower half
   sits below the 11-event MDE of 2.33; the abstract says so. The previously quoted MDE
   of 2.25 is the 12-event figure and was wrong for this cut.
2. WITHDRAWN: "outside the permutation null at every horizon". The coefficient
   permutation had never been run for the ladder (the code permuted only the AUC); run
   now, it gives p = 0.0005 at h=0..3 and p = 0.0015 at h=4, but 2 of 2,000 null draws
   exceed the h=4 coefficient and the h=4 null max AUC (0.79) exceeds the observed
   0.757. Strongly significant; not outside the null's support.
3. Composition disclosed: h=3 and h=4 exclude Wonga (3 pre-exit returns; first appears
   2016 H2 on a sheet that starts 2016 H1). The balanced 11-firm ladder (6.05, 7.54,
   5.33, 4.94, 3.12) shows the decay is horizon, not composition.
4. Timing honesty: the ladder is anchored to the exit year, not distress onset. h=4
   calendar gaps to the exit-year start run 25 to 55 months; Amigo's h=4 window overlaps
   its public lending pause. The claim "predates any public distress" is WITHDRAWN and
   replaced by "predates the exit year by at least 25 months". Leave-one-out at h=4: OR
   span 2.63 (drop Amigo) to 3.60; nothing crosses one or the 10-event MDE of 2.43.
5. WITHDRAWN: "the claims-management contamination story is tested and fails". The PPI
   test excludes only the PPI channel; post-2018 CMC affordability complaints land in
   Banking and Credit and are inseparable on public data. Replaced by the narrowed
   mechanism statement (Finding 2).
6. Small-sample magnitude checks added: Firth estimates at every rung (headline 6.28 vs
   MLE 6.50; h=4 3.01 vs 3.12; joint scale/surge 6.46/6.45), firm-cluster bootstrap for
   the headline (2.83 to 19.24), firm-level permutation for the headline (p = 0.0005,
   null absolute 95th percentile 0.588 against the row-level scheme's 0.583, null max
   1.10 against 1.12). "No Firth correction was needed" (which conflated separation
   with small-sample bias) is retired.
7. Event-type heterogeneity measured: administrations + CVA alone h0 OR 13.8 (7 events)
   / h4 2.98 (6 events, below that subset's own MDE of 3.14); without the three
   cessation/lapse events h4 OR 4.11 (8 events). No two
   events share a corporate group (F9: no duplicated firm_group among the 12).
8. Description errors fixed: 25 (not 26) panel rows strictly exceed the largest event z
   of 1.8335; uphold harmonisation is 2,102 + 525 = 2,627 (not 2,104 + 525); the 41.2
   per cent uphold comparator was a firm-level median, the row-level figure is 43.4 per
   cent; the uphold ladder runs h=0..3 only; ladder AUC permutation draws were 1,000 in
   the G2 run and are 2,000 here; 9 of 83 exiter pre-exit rows carry frequency-label
   windows, none of the 12 event rows does.

## Provenance, caveats and known limits

- Data: 27 FCA firm-level complaints workbooks (2012 H2 to 2025 H2, Consumer Credit sheet
  in 20 from 2016 H1) and 32 FOS business-level workbooks (2009 H1 to 2025 H1, 2024 H2
  missing at source, HTTP 404, no bypass attempted). Direct open downloads, byte counts
  and sha256 in `DATA-MANIFEST.md`. No registration, no wall, no scraping.
- Exit dating is year-granular public record fixed in the Stage-0 roster. The FCA Register
  layer (half-year-precise authorisation lapses) and Companies House accounts (the RQ2
  redress-versus-impairment decomposition) remain user-side unblocks; nothing here uses
  them. Panel-wide hazard work beyond the labelled proxy arm of Finding 4 waits on the
  Register.
- The risk set is the published FCA consumer-credit sheet, which is threshold-selected;
  the claim is scoped to lenders large enough to be named there. Quiet small failures
  (Oakam, Bamboo percentiles 0.35 and 0.49) show the flag has no purchase below the
  complaints-wave regime. Never-exiting controls may contain unverified true exits among
  the 165 proxy disappearances, which attenuates every reported gradient toward zero;
  reported estimates are conservative in that direction.
- The covariate is complaints TO the firm as reported BY the firm on its own return;
  count-form uphold vintages are harmonised with closed complaints as denominators, and
  12-month windows are converted to six-month-equivalent intensity. Residual
  window-staggering (start months differ across firms) is not adjusted beyond length.
- The FOS arm rides a name join measured at Stage-0 (55 to 84 per cent per period, median
  61 per cent); Findings 2 and 5 use roster aliases directly, so join loss affects the
  market comparators, not the exiter measurements.
- With 12 events, Wald inference leans on asymptotics; permutation nulls (2,000 seeded
  draws, within-period label swap, run for the coefficient AND the AUC at every rung
  since the review round, plus a firm-level variant for the headline) carry the
  significance claims, the clustered Wald interval is the quoted interval, and Firth and
  firm-cluster bootstrap estimates are the magnitude checks. No separation occurred (the
  largest event z is +1.83, 25 panel rows strictly exceed it, and the panel maximum is
  +2.68).
- Consumer Duty structural break, motor-finance monitoring, RQ2 decomposition and RQ4
  supply externality are out of G2 scope and untouched.
- Determinism: SEED=0 throughout; the only stochastic element is the seeded permutation
  generator. Full pipeline re-runs in about 31 seconds and reproduced all four JSON
  outputs byte-identically on consecutive runs.
