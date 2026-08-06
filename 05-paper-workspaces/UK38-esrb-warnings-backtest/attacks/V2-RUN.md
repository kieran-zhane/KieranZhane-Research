# UK-38 protocol v2 attack run, ANALYST round 2

Run 2026-08-06 against `attacks/ATTACK-REGISTER-V2.md`, sections 0 to 6 plus
Amendment 1. SEED = 0 throughout, shared venv, no pip installs, no git.

Code: `code/v2/r2common.py`, `code/v2/r2_a1.py` to `code/v2/r2_a8.py`,
`code/v2/r2_sweep.py`, `code/v2/r2_run_all.py`. Machine-readable output:
`results/v2_results.json`, per-attack parts `results/v2_parts/r2_a*.json`.

A prior ANALYST round ran A1 to A8 before Amendment 1 was appended; nothing from
it was destroyed (`results/v2_results_run1.json`, `attacks/V2-RUN-round1.md`).
This round independently re-implements all eight, as Amendment 1e requires for
A1, A5 and A8 and as extended here to the rest. The two implementations agree on
every determination; see the foot of this file.

## The gate

`attack_admissible` is true only when CONTROL-FALSE returns OVERTURNED and
CONTROL-TRUE returns SURVIVES, both through the same code path as the real
application with no parameter changed. No control was adjusted to make it pass.
Where a control involves random draws the verdict is modal over seeds 0 to 20
and the per-seed verdicts are printed. An inadmissible attack's result is not
reported and its claim is recorded as untestable.

## Result, one line each

| attack | claim | CONTROL-FALSE | CONTROL-TRUE | admissible | verdict |
|---|---|---|---|---|---|
| A1 | C1 register | OVERTURNED | SURVIVES | yes | **SURVIVES** |
| A2 | C2 composition | OVERTURNED 21/21 | OVERTURNED 20/21 | no | not reported |
| A3 | C3 milder shock | OVERTURNED 20/21 | WEAKENED 10/21, SURVIVES 2/21 | no | not reported |
| A4 | C4 unconditional contrast | OVERTURNED, both legs | SURVIVES 20/21 | yes | **SURVIVES** |
| A5 | C5 conditioned null | OVERTURNED | WEAKENED 17/21, SURVIVES 0/21 | no | not reported |
| A6 | C6 detectability | OVERTURNED | SURVIVES | yes | **SURVIVES** |
| A7 | C7 horse race | OVERTURNED 21/21 | OVERTURNED 12/21 | no | not reported |
| A8 | C8 vintage | OVERTURNED | SURVIVES 21/21 | escape binds first | NOT IMPLEMENTABLE |

Three admissible, four inadmissible, one not implementable. Claim status:
C1 SURVIVES, C4 SURVIVES, C6 SURVIVES; C2, C3, C5 and C7 UNTESTABLE by the
attacks registered against them; C8 DROPPED under the registered escape.

---

## A1 vs C1, register. ADMISSIBLE, SURVIVES

Country-name table generated from three code tables read off disk (tz database
`iso3166.tab`, EBA `TR_Metadata` Country sheet, three Eurostat geo label
dictionaries): 317 names over 253 ISO codes, none typed in the script. Both HTML
snapshots sha256-verified against the manifest.

CONTROL-FALSE. Two 2016 residential real estate entries deleted and one
non-residential title rewritten to contain the phrase: 24 acts, 17 warned,
OVERTURNED on three triggers.

CONTROL-TRUE, as replaced by Amendment 1c. The phrase re-cased in 26 act titles,
all 38 and 138 entry blocks reversed in document order, 4 country names replaced
by alternative valid forms from the same on-disk tables; both files byte-
different from source. The alternative forms landing inside residential real
estate act titles are `Britain (UK)` in ESRB/2016/12 and `Czechia` in
ESRB/2019/10. Verdict SURVIVES.

That the amended control can fail was demonstrated, not asserted. A brittle
extractor differing only in `\b` word boundaries and case-sensitive matching
returns SURVIVES on the untouched snapshots and OVERTURNED on the amended
control, because `\bBritain \(UK\)\b` cannot match. The identity round trip is
kept as a plumbing check, SURVIVES, and does not count towards admissibility.

REAL. 26 country-specific acts, 18 warned countries (AT BE BG CZ DE DK FI FR GB
HR HU IS LI LU NL NO SE SK), 13 controls as the complement of the 31-state
universe, adoption years 2016, 2019 and 2021 only, zero symmetric-set-difference
discrepancies, zero publication-date mismatches.

## A2 vs C2, composition. INADMISSIBLE

Derived indicator set K = 10, enumerated from the panel's numeric columns by
measurement date. CONTROL-FALSE, leverage drawn identically in both groups and price growth given
a +20 pp warned shift: OVERTURNED on all 21 seeds.

CONTROL-TRUE, leverage given the registered +5.5 pp warned shift and price
growth drawn identically: OVERTURNED on 20 of 21 seeds. The attack returns
OVERTURNED on a construction built so that C2 is true.

Why, computed. The realised pooled standard deviation of household debt to GDP
change is 12.04 pp, so the registered +5.5 pp shift is 0.46 of a standard
deviation. At 16 warned against 12 controls the exact Mann-Whitney rarely
reaches the raw p below 0.005 that Holm over ten indicators demands. Seed 0
returns leverage raw p 0.241, Holm-adjusted 0.722.

Not a reported result, recorded for the DESIGNER: on the real data the common
sample is 28 countries, leverage raw p 0.0113, Holm-adjusted 0.1013, price
growth raw p 0.6978, drop-GB-and-NO leverage p 0.0091.

## A3 vs C3, milder realised shock. INADMISSIBLE

CONTROL-FALSE, within-regime draws identical and the pooled contrast
manufactured entirely by a euro-regime offset: OVERTURNED on 20 of 21 seeds. The
opposite-sign offset also returns modal OVERTURNED.

CONTROL-TRUE, warned countries carrying the registered -14.1 pp path shift and
-1.96 pp rate shift inside both currency regimes: WEAKENED on 10 seeds,
OVERTURNED on 9, SURVIVES on 2. Modal WEAKENED.

Why, computed. The non-euro subsample is 7 warned against 2 controls. With two
controls the smallest attainable two-sided exact Mann-Whitney p is 0.056, so the
registered WEAKENED limb, "either subsample p exceeds 0.10", fires on nearly any
draw and SURVIVES is close to unreachable whatever the data say.

Not a reported result: on the real data the pooled Hodges-Lehmann shift is
-15.99 pp (p 0.013), euro-only -19.48 (p 0.0057), non-euro-only -8.98 (p 0.667),
no sign flip in either regime; the level-conditioned mortgage-rate contrast is
+2.00 pp with rank permutation p 0.0051.

## A4 vs C4, unconditional contrast and its absence in arrears. ADMISSIBLE, SURVIVES

Balanced bank panel built from EBA TE2022 (2021Q4, 63 reporting banks) and
TE2025 (2025Q2, 66 banks), exposure class 406, counterparty-country cells,
keeping only banks reporting at both dates.

CONTROL-FALSE, banking. Synthetic two-vintage panel in which no bank's true
defaulted share moves and four zero-default banks per warned country exit:
unbalanced +1.025 pp, balanced +0.017 pp, OVERTURNED, modal over 21 seeds.
CONTROL-FALSE, arrears. The same panel with a +1.0 pp warned arrears shift:
OVERTURNED, modal over 21 seeds.

CONTROL-TRUE. The same exits plus a true +1.0 pp warned rise present in the
balanced subset, arrears drawn identically: SURVIVES on 20 of 21 seeds.

REAL. Balanced mean difference +0.895 pp, label-permutation p 0.00908 at 100,000
draws, Hodges-Lehmann +0.619 pp [+0.202, +1.782], 15 warned against 9 controls.
17 of 24 countries retain at least 80 per cent of 2021Q4 exposure mass, above
the registered floor of 15, and on that subset the difference is +0.990 pp with
p 0.00019. The unbalanced difference is +1.004 pp with p 0.02116, reproducing
the pipeline's headline +1.00 pp. The arrears contrast on the matched country
set is +0.579 pp with p 0.10179, above the 0.05 that would have falsified the
second half of the claim. No limb fires.

## A5 vs C5, conditioned null. INADMISSIBLE

CONTROL-FALSE, +1.00 pp added to every warned country's outcome: OVERTURNED,
95.7 per cent of the level curve clearing the bar.

CONTROL-TRUE, the S3 conditioner fit plus residuals permuted across countries:
WEAKENED on 17 seeds, OVERTURNED on 4, SURVIVES on none of the 21.

Two reasons, both computed. The second is the structural one.

1. The registered construction does not set the warned effect to zero, only to
   zero in expectation. Over 5,000 residual permutations the S3 warned
   coefficient has mean +0.005 pp and standard deviation 0.189 pp against a
   0.58 pp threshold, and over the 21 registered seeds it ranges from -0.580 to
   +0.519 pp.
2. The curve enumerates every conditioner subset of size 0 to 3, so it contains
   the unconditional specification and every under-conditioned one, and C5 is
   not asserted for those. On the seed-0 claim-true panel the unconditional
   warned coefficient is +1.402 pp (p 0.0012), the starting-share-only one
   +0.606 pp (p 0.0012) and the S3 one +0.519 pp, so 66.7 per cent of the level
   curve returns beta above +0.58 pp with p below 0.05 on a panel the register
   calls claim-true. A curve-share threshold cannot separate a true conditioned
   null from a false one while the curve is dominated by specifications the
   claim does not cover.

Not a reported result, recorded: K = 10, 93 of 176 subsets fitted at n >= 20,
level-curve hit share 0.086, rank-curve hit share 0.570, worst level spec
[silc_2021, boom_hpi_15_21] at beta +1.019 pp p 0.0144, 2020Q1 starting-share
refit beta -0.119 pp p 0.614, and the Amendment 1c leave-one-country-out limb
giving [-0.120, +0.120] pp with the worst cell at drop HU, +0.120 pp, p 0.595.
The registered 2021-cohort refit is not estimable: dropping the 2016 and 2019
recipients leaves n = 14, below the registered minimum of 20.

## A6 vs C6, detectability. ADMISSIBLE, SURVIVES

Injection-recovery over d in {0.00, 0.25, 0.50, 0.58, 0.75, 1.00, 1.50} pp,
1,000 replications each, Freedman-Lane at 2,000 draws, levels and ranks.
CONTROL-FALSE, the warned indicator replaced by 1[2021Q4 starting share below
its sample median], which shares 52.5 per cent of its variance with the
conditioner: power at 0.58 pp is 0.604, below the registered 0.70, OVERTURNED.

CONTROL-TRUE, the 240-country replicated panel: size 0.044 at d = 0 and power
1.000 from d = 0.25 upward, SURVIVES.

REAL. Size at d = 0 is 0.072, inside the registered 0.075 ceiling but not
comfortably. Level-scale rejection rates across the grid are 0.072, 0.221,
0.699, 0.815, 0.984, 1.000, 1.000, so power at 0.58 pp is 0.815 and d80 is
0.58 pp. That is the number that replaces the algebraic MDE in the abstract.
Rank-scale rates are 0.051, 0.246, 0.594, 0.719, 0.894, 0.999, 1.000.

## A7 vs C7, horse race. INADMISSIBLE

Derived indicator set of 9 after excluding the conditioner itself, rank-scale
Freedman-Lane conditioned on the 2021Q4 starting share at 100,000 draws, Holm
across the set, both outcome systems.

CONTROL-FALSE, outcome generated from house price growth alone at Spearman
+0.53: OVERTURNED on all 21 seeds. At seed 0 both limbs fire, leverage Holm
1.000 and price growth Holm 0.0405 with the claim's own sign.

CONTROL-TRUE, outcome generated from household debt to GDP change alone at the
same +0.53: OVERTURNED on 12 of 21 seeds, SURVIVES on 9. Modal OVERTURNED.

Why, computed. Holm over nine indicators requires the smallest raw conditioned p
below 0.0056. An outcome generated from leverage alone at Spearman 0.53 with
n = 24 does not reach that in most draws; seed 0 gives realised rho 0.415,
conditioned p 0.0667, Holm 0.534. The attack rejects a true claim more often
than not.

Not a reported result: on the real data leverage has rho +0.529, conditioned
rank p 0.0213, Holm-adjusted 0.192, and no rival scoreboard-family indicator
clears Holm on either the registered narrow reading or the broader one that also
counts leverage level and debt service.

## A8 vs C8, vintage. NOT IMPLEMENTABLE, C8 DROPPED

Both 2021-12-09 PDFs sha256-verified. Recovery of as-of-vintage country values
yields 1 of 24 countries for household debt and 0 of 24 for residential property
price growth, so 0 for both, against the registered floor of 18. The registered
escape binds, C8 is dropped, and vintage leakage is reported as an untestable
limitation with the recovered count stated. The reason is the source, not the
parser. The dashboard prints country labels
and axis tick labels in its text layer while the per-country values are drawn as
vector bars; Annex II is prose and carries no country values; and the nearest
published items are different indicators, household debt to gross disposable
income (chart 2.10) and over- and undervaluation of residential property prices
(chart 3.12). The highest count of ISO-adjacent numbers on any page of either
document is 5.

The amended controls were run on the substitution machinery for the record and
behaved as registered: CONTROL-FALSE OVERTURNED, and the Amendment 1c
CONTROL-TRUE SURVIVES on all 21 seeds at vintage-to-current rank correlation
0.972 with beta -0.030 and p 0.883. The repair to that control is sound; the
source document is what fails.

---

## Withdrawal sweep

94 surviving instances of the twelve dropped items across four prose documents:
`manuscript/MANUSCRIPT.md` 55, `RESULTS.md` 19, `STAGE0.md` 13, `SPEC.md` 7.
Largest categories: MDE-as-informativeness 33, self-defeating prophecy 11,
first-ness 9. File-and-line list in `results/v2_parts/r2_sweep.json`. Nothing was
edited; the sweep is a report and the rewrite is the DESIGNER's to commission.

## Deviations from the register

1. A1. The register takes the adoption year from `isoDate`, but `isoDate` is the
   publication date, which the register's own WEAKENED limb reserves for that
   use, and two 2021 acts were published in 2022. Adjudicated on the adoption
   date in the act title; the literal `isoDate`-year reading was also computed
   and returns the same verdict, so nothing turns on it.
2. A1. The name table is the union of three on-disk code tables rather than
   `iso3166.tab` alone, because the amended CONTROL-TRUE needs alternative valid
   name forms and `iso3166.tab` supplies one for GB only. No name is typed.
3. A3. The CONTROL-FALSE is registered as a "+15 pp path advantage" to euro
   members. The claim asserts a weaker, that is lower, price path, so it is
   implemented as a -15 pp shift in HPI growth for euro members; the opposite
   sign was run too and gives the same modal verdict.
4. A3. Computation (ii) specifies rank-scale Freedman-Lane while the threshold
   is a level-scale point estimate in pp. Adjudicated exactly as written, both
   p values reported.
5. A5. The registered 2021-cohort refit is not estimable at the registered
   minimum of 20: dropping the 2016 and 2019 recipients leaves n = 14. Recorded
   under the register's own "not estimable" handling.
6. A7. The indicator set is derived; the scoreboard family label attached to
   each derived indicator is assigned from the register's own prose enumeration.
   Adjudicated on that enumeration, with the broader reading also computed.
7. A8. In the CONTROL-FALSE the -8 pp warned shift is applied after the
   rank-0.70 quantile perturbation, so the rank correlation the attack measures
   is 0.40 rather than 0.70. Both steps are as registered; their composition is
   what the attack sees.

## Independent replication of the prior round

The prior round, run before Amendment 1 on separate code, reached the same eight
admissibility determinations and the same three surviving verdicts. The only
numerical divergence is A7's CONTROL-TRUE seed count, 11 of 21 there against 12
here, which does not move the modal verdict.

## What this leaves

Three claims are adjudicated and stand: C1, the register; C4, the unconditional
contrast on a constant-composition bank panel with no counterpart in the arrears
system; and C6, detectability, now carried by a simulated power curve rather than
by an algebraic identity. C8 is dropped under its own registered escape.

C2, C3, C5 and C7 are untestable by the attacks registered against them, and C5
is the headline. Section 5 of the register states the consequence in advance: if
C5 falls the paper does not exist in its present form. It has not been
overturned; the design registered to test it cannot return SURVIVES on a
construction where it is true, which under the v2 gate is the same practical
outcome and a cleaner one to report.

The common shape of the four failures is not the wave-3 defect. None of these
attacks is unfailable. Three cannot succeed: A2, A3 and A7 reject at the effect
sizes the claim itself asserts, because Holm over ten indicators, a two-country
control subsample and Holm over nine indicators demand more separation than 24
to 28 countries can supply. A5 fails more instructively: its candidate space is
wider than its claim, so a panel built to make the claim true still trips it. An
attack that cannot fail and an attack that cannot pass are both
non-discriminating, and only the two-sided control finds the second kind.
