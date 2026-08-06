# UK-38 protocol v2 run log: the eight registered attacks and their controls

ANALYST record. Register: `attacks/ATTACK-REGISTER-V2.md`, not editable here.
Scripts: `code/v2/`, run in the shared venv, SEED = 0, deterministic.
Machine-readable output: `results/v2_results.json`, per-attack parts in
`results/v2_parts/`.

The admissibility gate is the register's section 3: an attack is admissible only
when CONTROL-FALSE returns OVERTURNED and CONTROL-TRUE returns SURVIVES. An
attack failing either is deleted and its claim is reported as untestable. No
threshold in the register was moved, and no control was repaired after it failed.

---

## 1. Result table

| attack | claim | CONTROL-FALSE | CONTROL-TRUE | admissible | verdict |
|---|---|---|---|---|---|
| A1 | C1 register | OVERTURNED | SURVIVES | yes | **SURVIVES** |
| A2 | C2 composition | OVERTURNED 21/21 | OVERTURNED 20/21 | no | claim untestable |
| A3 | C3 milder shock | OVERTURNED modal | WEAKENED modal | no | claim untestable |
| A4 | C4 balanced contrast | OVERTURNED, both halves | SURVIVES | yes | **SURVIVES** |
| A5 | C5 conditioned null | OVERTURNED | WEAKENED modal, 0/21 SURVIVES | no | claim untestable |
| A6 | C6 detectability | OVERTURNED | SURVIVES | yes | **SURVIVES** |
| A7 | C7 horse race | OVERTURNED 21/21 | OVERTURNED 11/21 | no | claim untestable |
| A8 | C8 vintage | not run | not run | not implementable | claim dropped |

Three claims carry an attack shown capable of failing, and survive it: C1, C4 and
C6. C8 falls to the register's own escape clause. C2, C3, C5 and C7 are reported
as untestable by the attacks registered against them. That is a statement about
the attacks and the sample size, not a statement that the claims are false.

---

## 2. A1 vs C1, register. ADMISSIBLE, SURVIVES

Both archived HTML snapshots were sha256-verified against `data/raw/MANIFEST.md`
before parsing. Act identifiers were enumerated by the pattern
`ESRB/[0-9]{4}/[0-9]{1,2}`; residential real estate classification is a
case-insensitive text rule on the title alone; the country is matched against a
314-name table built at run time from `/usr/share/zoneinfo/iso3166.tab` (the
public-domain ISO 3166 alpha-2 table) and the EBA transparency-exercise Country
dimension sheet. No country name is typed in the attack code, and the table is
the whole world rather than a 31-name shortlist, so no country can be excluded a
priori.

Derived independently: 26 country-specific residential real estate acts, a warned
set of 18 countries (AT BE BG CZ DE DK FI FR GB HR HU IS LI LU NL NO SE SK), zero
adoption-year discrepancies and zero publication-date discrepancies against the
pipeline register.

CONTROL-FALSE, two 2016 residential real estate entries deleted and one
non-residential warning title rewritten to read as residential real estate: 24
acts, 17 warned, OVERTURNED on three independent triggers. CONTROL-TRUE, identity
round trip through the same comparison code: SURVIVES.

## 3. A2 vs C2, composition. INADMISSIBLE

Derived indicator set, printed by the script with every one of the 24 numeric
panel columns and its exclusion reason, K = 10: `eba_t0_share_pct`,
`eba_pre_share_pct`, `d_pre_pp`, `silc_2021`, `boom_hpi_15_21`,
`hh_debt_gdp_2021`, `d_hh_debt_15_21`, `dsr_2021q4`, `policy_2021m12`,
`mir_out_2021m12`.

CONTROL-FALSE returns OVERTURNED on all 21 seeds. CONTROL-TRUE, the registered
construction with a genuine +5.5 pp warned leverage shift, returns OVERTURNED on
20 of 21 seeds: at seed 0 the leverage raw p is 0.241 and the Holm-adjusted p is
0.722. A 5.5 pp shift against the pooled realised dispersion of 12.04 pp is not
detectable at a Holm bar over ten indicators at these group sizes, so the attack
cannot return SURVIVES on data built so that C2 is true. It is one-sided and is
deleted.

## 4. A3 vs C3, milder realised shock. INADMISSIBLE

Currency regime is taken from the panel's own `policy_area` field (XM for euro
and euro-shadowing members), not from a list written here.

CONTROL-FALSE, price path drawn identically within regime with a 15 pp regime
offset so the pooled contrast is purely compositional, returns OVERTURNED as the
modal verdict. CONTROL-TRUE, warned countries carrying a -14.1 pp path shift and
a -1.96 pp outstanding-rate shift inside both regimes, returns WEAKENED as the
modal verdict over seeds 0 to 20 and never SURVIVES at seed 0. The binding reason
is structural: the non-euro subsample contains 2 control countries, so its
Mann-Whitney p cannot fall below the 0.10 the attack's own WEAKENED clause
requires, whatever the data say. Deleted.

## 5. A4 vs C4, balanced bank panel. ADMISSIBLE, SURVIVES

This is the threat `SPEC.md` named and that no attack in the wave-3 record ever
touched. 2021Q4 is carried only by the TE2022 vintage and 2025Q2 only by TE2025,
so the two country cells aggregate different reporting banks by construction: 63
banks at 2021Q4, 66 at 2025Q2.

Balanced rebuild, retaining per counterparty country only banks with a
non-missing exposure class 406 original exposure at both dates:

- balanced unconditional mean difference **+0.895 pp** (se 0.327),
  label-permutation p **0.00905**, Hodges-Lehmann +0.619 pp [+0.202, +1.782],
  15 warned against 9 controls;
- 24 countries balanced, **17** retaining at least 80 per cent of 2021Q4 exposure
  mass; on that subset the difference is +0.990 pp at p 0.00019;
- unbalanced comparator +1.004 pp at p 0.02195, so the reported contrast is not a
  recomposition artefact, and holding the bank panel constant makes it smaller
  but more precise;
- arrears leg on the matched country set: +0.579 pp, permutation p **0.0976**,
  above the 0.05 falsification bar, so the second measurement system still shows
  no contrast of this size.

No falsification condition fires. Controls: CONTROL-FALSE banking, in which
low-default banks exit warned countries and manufacture a +1.025 pp unbalanced
rise against a +0.017 pp balanced one, returns OVERTURNED; CONTROL-FALSE arrears,
run on the claim-true banking panel with the arrears series shifted +1.0 pp,
returns OVERTURNED at arrears p 0.0034, which is the arrears-side sensitivity
demonstration the wave-3 record never had; CONTROL-TRUE, the same bank exits plus
a true +1.0 pp rise that is present in the balanced subset, returns SURVIVES at
+1.017 pp, p 0.00005, 24 countries at 80 per cent mass, arrears p 0.505.

## 6. A5 vs C5, conditioned null. INADMISSIBLE

Derived conditioner set K = 10; 176 subsets of size 0 to 3 enumerated
programmatically, 93 fitted and 83 dropped for an estimation sample below 20
countries. Freedman-Lane at 20,000 draws, the ten most extreme on each scale
re-run at 100,000.

CONTROL-FALSE, +1.00 pp added to every warned country: OVERTURNED, with 95.7 per
cent of the level curve clearing the bar. CONTROL-TRUE, outcome replaced by the
S3 conditioner fit plus residuals permuted across countries so the warned effect
is exactly zero: **WEAKENED on 17 seeds, OVERTURNED on 4, SURVIVES on none**. At
seed 0, 66.7 per cent of the level curve returns beta above +0.58 pp at p below
0.05 although the true conditional warned effect is zero by construction, because
the sparse subsets do not absorb the composition the warned set is selected on;
89.2 per cent of the rank curve clears p 0.05.

The attack cannot return SURVIVES on a dataset built so that C5 is true. This is
the failure the two-sided gate exists to catch, and it is the decisive one for
this paper: the conditioned null cannot be certified by the specification-curve
test registered against it.

## 7. A6 vs C6, detectability. ADMISSIBLE, SURVIVES

Injection-recovery on the real panel, 1,000 replications per effect size, outcome
rebuilt each replication as the S3 conditioner fit plus permuted residuals, tested
by Freedman-Lane at 2,000 draws. Level-scale rejection rates:

| d, pp | 0.00 | 0.25 | 0.50 | 0.58 | 0.75 | 1.00 | 1.50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| level | 0.072 | 0.221 | 0.699 | **0.815** | 0.984 | 1.000 | 1.000 |
| rank | 0.051 | 0.246 | 0.594 | 0.719 | 0.894 | 0.999 | 1.000 |

**d80 = 0.58 pp**, power at 0.58 pp is **0.815**, size at d = 0 is **0.072**,
inside but close to the registered 0.075 ceiling. This is the number that
replaces the algebraic MDE of 2.802 x se in the abstract.

CONTROL-FALSE, the warned indicator replaced by a near-collinear pseudo-indicator
(1 when the 2021Q4 starting share is below its sample median): power at 0.58 pp
is 0.604, OVERTURNED. CONTROL-TRUE, a 240-country panel built by replicating each
real country ten times with independent residual draws: power 1.000 at 0.58 pp,
size 0.044, SURVIVES.

## 8. A7 vs C7, horse race. INADMISSIBLE

Derived indicator set K = 9 (the conditioner `eba_t0_share_pct` cannot be
conditioned on itself and is removed mechanically). Scoreboard family labels are
printed beside every row.

CONTROL-FALSE, outcome generated from HPI growth alone at rho +0.53: OVERTURNED
on all 21 seeds. CONTROL-TRUE, outcome generated from household debt to GDP
change alone at the same rho +0.53: OVERTURNED on 11 of 21 seeds, modal
OVERTURNED, seed 0 leverage conditioned p 0.067 and Holm-adjusted 0.534. A
Spearman correlation of +0.53 at n = 24 cannot clear a Holm correction over nine
indicators, so the attack's multiplicity bar sits above the effect size the claim
asserts and the attack can only overturn. Deleted.

## 9. A8 vs C8, vintage. NOT IMPLEMENTABLE, C8 DROPPED

Both 2021-12-09 PDFs sha256-verified. Countries recovered for both conditioners:
**0 of 24**, against the registered escape threshold of 18. The dashboard's text
layer carries country labels and axis tick labels only; the values are drawn as
vector bars. Neither document publishes household debt to GDP or 2015 to 2021
residential property price growth as a country-level series at all: the nearest
items are household debt to gross disposable income (chart 2.10), an aggregate
debt-to-GDP stacked bar (chart 2.5) and one-year and three-year price changes to
2021Q2 (chart 3.13). Annex II is prose. Per the register's escape clause C8 is
dropped, vintage leakage becomes a stated limitation with the recovered count of
0 of 24 on the record, and no partial-coverage version was attempted.

---

## 10. Deviations from the register, with reasons

1. **A2 and A7 date filter.** Registered as "measurement date on or before the
   last adoption date 2021-12-02"; implemented as measurement end date on or
   before 2021-12-31. Reason: every 2021-dated annual and quarterly series has a
   measurement end of 2021-12-31, including both indicators the falsification
   conditions are written about, so the literal cut-off empties the derived set
   of them and makes both attacks unimplementable. Closest faithful version: the
   end of the final adoption year.
2. **A1 adoption year.** Registered as taken from the `isoDate` attribute;
   `isoDate` is the publication date and the 2021 cohort was published in
   February 2022, so adoption year is read from the adoption date carried in the
   act title, which is what the pipeline stores, and `isoDate` is compared under
   the register's own WEAKENED publication-date clause.
3. **A3 mortgage-rate leg.** The computation is registered on the rank scale but
   the threshold, 0.98 pp, is a level-scale magnitude. Implemented as the
   registered rank-scale Freedman-Lane p together with the level-scale point
   estimate, the only scale on which 0.98 pp is defined. The level-scale p is
   printed too.
4. **A3 CONTROL-FALSE offset direction.** "A +15 pp path advantage assigned to
   euro area members" implemented as a 15 pp weaker 2021-24 path for euro
   members, the direction that reproduces the claimed pooled contrast. Magnitude
   as registered.
5. **A4 adjudication scope.** "The balanced-panel unconditional mean difference"
   read as the primary balanced panel over all balanced countries; the 80 per
   cent mass subset enters only through the registered country-count condition.
   Both are computed and printed.
6. **A4 CONTROL-FALSE arrears half.** Run on the CONTROL-TRUE banking panel with
   the arrears series shifted +1.0 pp, so that only the arrears condition can
   fire. The literal alternative, shifting arrears on the claim-false banking
   panel, returns OVERTURNED through the banking conditions and would demonstrate
   nothing about the arrears leg's sensitivity, which is defect U4 and the whole
   reason this control exists.
7. **A5 2021-cohort refit.** The register lists AT and DE among the seven 2021
   recipients while also instructing that 2016 and 2019 recipients be dropped.
   Implemented as warned equal to the seven 2021 recipients, dropping 2016 and
   2019 recipients not among them, so AT and DE are retained as warned. The
   resulting sample is 15 countries, below the register's own floor of 20, and is
   recorded as not estimable at that floor rather than fitted below it.
8. **A5 "ten most extreme".** Read as the ten smallest permutation p on each
   scale, re-run at 100,000 draws.
9. **A6 seeding.** Each replication's Freedman-Lane seed is drawn from the
   SEED = 0 master generator, so the whole simulation is deterministic.
10. **A8.** Conditioner recovery implemented as a text-layer extraction over both
    archived PDFs with a caption match on the indicator and a country-code
    adjacency rule. The escape fired at 0 of 24.

---

## 11. Withdrawal sweep

`code/v2/sweep_withdrawn.py` greps the workspace for the distinctive numbers and
phrases of every claim dropped in section 2 of the register, plus the claims whose
attacks came back inadmissible. It reports **110 surviving instances** across
`RESULTS.md`, `SPEC.md`, `STAGE0.md` and `manuscript/MANUSCRIPT.md`, including 28
for the MDE-as-informativeness formulation, 24 touching the vintage claim, 11
first-ness instances, 10 for the binary contingency arm, 9 for the Rose and
Spiegel and Frankel and Saravelos power comparison, 7 for the
self-defeating-prophecy finding, 5 for the least-favourable rule and 3 for the
"flagged, not claimed" formulation. Nothing was edited: the sweep is a report,
and the removals belong to the rebuild that follows this run.

## 12. What this run leaves standing

Certified by an attack shown capable of failing: **C1**, the register; **C4**, the
constant-composition banking contrast of +0.895 pp at permutation p 0.009 with no
counterpart in the arrears system; and **C6**, detectability, at d80 = 0.58 pp
and 81.5 per cent power against a 0.58 pp warned excess.

The conditioned null, C5, which is the current paper's headline, has no admissible
attack and cannot be presented as a certified finding on this evidence. C2, C3 and
C7 are in the same position, and C8 is dropped. What survives is a shorter
measurement paper: what the ESRB warned set was, what the realised bank-level
deterioration contrast is once the bank panel is held constant across
transparency-exercise vintages, and how large an effect this design can resolve.
The conditional question is beyond the resolving power of 24 countries under a
multiplicity-controlled, derived specification-curve standard, and saying so is
the finding.
