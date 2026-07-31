# UK-35 response to reviewers (round 2)

The round-one response is preserved unchanged at `manuscript/response-to-reviewers-round1.md`.
This document answers the round-two pass, in which an adversarial number-verifier checked 92 claims
against the released artefacts and returned CLAIM_FAILS with seven material failures, and three
referees returned the paper at reject, major revision and major revision.

Nothing below was conceded on the strength of a report. Every finding was recomputed from
`data/processed/ew_pairs.parquet`, `data/processed/fr_pairs.parquet` and
`data/processed/nl_repeat_pairs_202607.csv` before any text was altered, by a new script
`code/9x_redteam_fixes.py` writing `results/redteam_fixes.json` at seed zero. Where a number is
quoted below it comes from that file, and the winning cut is named with it. A short section at the
end records the three places where a reviewer was wrong, because a response that concedes
everything is not a response.

The honest summary. The measurement survives and every descriptive count reproduces. What does not
survive is a set of interpretive claims built on top of it, and the response to those is withdrawal
rather than softening. Eleven claims are withdrawn by name in the list below and in Section 5.10 of
the revised manuscript. One of the withdrawals produces a better paper than the claim it replaces:
the England and Wales disagreement rate is not a stable quantity that a single window estimates
noisily, it is a trending quantity that has roughly doubled in fourteen years, and that is a larger
result than the design-effect framing it displaces.

## Claims withdrawn

1. That the stock figure is unbiased and only the single-window design is noisy (Section 5.9,
   RESULTS Finding 0).
2. That the stock rate is the median month, offered as evidence for (1).
3. That the newest month sits high in the monthly distribution (Section 5.9).
4. That the Netherlands is the lowest of the three registers on the matched basis, and the
   register-design reading built on the inversion (abstract, Sections 5.9 and 7).
5. That the characteristics-identical restriction removes disagreement asymmetrically (Sections 1
   and 5.2).
6. That the prior study's monotonicity identification survives directionally, that is, that this
   paper corroborates it (Sections 1, 2.6 and 5.2).
7. That the same-day pairs are directionally net-worsening, and the caveat on phi that rests on
   that direction (Sections 4.1 and 5.5).
8. That the Dutch pair population over-represents band F relative to the register (Section 5.8).
9. That the Dutch band-by-building-type reweight is set aside because it retains only a quarter of
   register mass (Section 5.8).
10. That only the Netherlands publishes its calculation method and release (Section 3.3).
11. That same-survey-date pairs never enter the headline (Section 5.5), and that pairs spanning two
    Dutch releases disagree at 54.2 per cent (abstract, Sections 5.8 and 6.4).

## Verifier, material failure 1: the flagship methodological claim

The verifier found that Section 5.9's reading of the basis effect is refuted by the paper's own
monthly series. Recomputed: across the 144 qualifying England and Wales months the least squares
slope on month index is +0.1537 percentage points per month, Pearson r 0.533, t 7.51 on 142 degrees
of freedom, p 6.0e-12; Spearman rho 0.520, p 2.4e-11; a fitted rise of 21.98 points across the
series. The fitted value at the matched month is 45.20 per cent against a stock rate of 31.47, so
13.73 of the 18.41-point basis effect is trend and 4.68 points is which month. The mean of the last
twelve qualifying months is 49.58 per cent against the matched month's 49.88. By year of second
certificate the headline runs 19.62 per cent in 2020, 51.76 in 2022, 27.46 in 2024 and 56.91 in
2026. Detrending takes the design effect from 63.52 to 45.55. Every figure the verifier reported
reproduces.

The two supporting arguments also fail, and for the reason given. The stock rate is the
pair-weighted mean of the monthly rates by construction, so its agreement with a summary of those
rates is arithmetic; we recompute it at 31.546 per cent over the qualifying months against a stock
of 31.470. The median coincidence fails in France, where the monthly median of 22.679 per cent
stands 5.267 points above the stock rate of 17.412.

Claims 1, 2 and 3 are withdrawn. Section 5.9 is rebuilt around what is true: the England and Wales
rate is non-stationary and has roughly doubled, so a pooled register-wide reliability figure is a
dated object and must be quoted with its date. We agree with the verifier that this is the more
interesting and more policy-relevant finding, and it now leads the section and appears in the
abstract.

One point of care, since the programme has just been caught twice with attacks that could not fail.
The replacement claim is a claim that a test could have refused. What would overturn it is a slope
indistinguishable from zero. The identical test applied to the 59 qualifying French months returns
+0.0629 points per month at p 0.30, not significant, so the test demonstrably returns "no trend"
when there is none, and the trend claim is made for England and Wales alone. France is not a
rhetorical concession; it is the control that gives the England and Wales result its content.

## Verifier, material failure 2: the Dutch population defect

Confirmed exactly. `code/10_matched_inflow.py` line 421 reads the Dutch pair panel with
`pd.read_csv(..., dtype=str)` and never fills NA, so blank Gebouwtype, Gebouwsubtype and
Gebruiksoppervlakte become NaN and the equality filter at lines 429 to 430 drops those pairs
because NaN does not equal NaN. Reproduced: the buggy path yields 90 pairs at 55.556 per cent, the
corrected path 443 at 27.540 per cent, matching the 443 that `09_nl_mutation_pairs.py` builds on
in-memory strings.

Recomputed on the true 443 pairs: band-only reweight 29.175 per cent at Kish effective n 356 with
100.0 per cent of register mass, against a published 51.335 per cent at n 51 and 98.19 per cent;
band-by-building-type reweight 36.916 per cent at Kish n 118 with 90.61 per cent of mass, against a
published 48.372 per cent at n 23 and 26.65 per cent; band F share 2.709 per cent against a
register 2.676; band G share 5.192 against 2.669; gap mix 93.679 per cent within ninety days at a
median of 7 days, against 95.556 per cent and 15 days.

Claims 8 and 9 are withdrawn. One correction to the verifier's phrasing, recorded below in the
"where the reviewers were wrong" section: the over-representation claim collapses for band F but
survives for band G, which sits at roughly twice the register share, and the revised Section 5.8
restates it at that narrower scope rather than dropping it entirely. The direction of attack two is
unchanged, since both corrected reweights still move the Dutch rate up.

## Verifier, material failure 3: the least-favourable-cut breach

Confirmed, and the fix goes further than the finding asked for. `10_matched_inflow.py` did compute
`matched_inflow_pre_rdsap10_window` at 2025-06 with a register-reweighted retrofit-stripped cut of
38.904 per cent on 689 pairs, and `least_favourable()` did minimise over a hand-picked two-element
set that excluded it.

Rather than adding one candidate, the rule is now stated with a number and applied as a mechanical
minimum over the full factorial of every dimension the pipeline varies, in `9x_redteam_fixes.py`,
with two tiers and a defensibility floor of Kish effective n at least 200 and at least 90 per cent
of register mass. Tier one holds the target population fixed and varies only the measurement:
interval window, characteristics restriction, calculation-release equality, reweighting, outcome
scale and observation window. Tier two restricts the population by transaction type, tenure,
dwelling kind or certificate status, which is a different quantity. The abstract carries the
tier-one minimum and names the tier-two minimum beside it, so no lower value the pipeline produces
is left out of the paper.

Results, with the published value first: matched England and Wales 44.67 becomes 44.12 (tier one)
with 31.51 (tier two); matched France 28.90 becomes 28.24 with 20.61; matched Netherlands 27.43
becomes 24.15 with 23.43; stock England and Wales 24.82 becomes 25.60 with 22.86; stock France
17.41 becomes 15.06 with 13.39. The England and Wales stock figure goes up, and we say so plainly:
24.82 was itself a tier-two number, since it removes retrofit-programme recertifications, and a
rule that admits some subpopulation cuts and not others is not a rule. Both tiers are now printed
in the abstract sentence.

On the window, we have taken a position the verifier did not ask for and should state it. Folding
the alternative window into the cross-register table would compare three registers on three
different windows, which is the error the matched basis exists to prevent, and the Netherlands has
exactly one window in existence, so it cannot supply an alternative at any price. The window
minimum is therefore reported as a separate, labelled sensitivity: England and Wales at 2025-06
gives a tier-one minimum of 34.23 per cent and France at 2024-06, the symmetric choice of the last
complete month before its own instrument change, gives 17.13 per cent. Both numbers are in Section
5.9. The size of that sensitivity is the non-stationarity result restated.

## Verifier, material failure 4: the French identical-calculation-release cut

Confirmed to the digit. `04_headline.py` computes `le2y_within_era_same_version_char_full_strict`:
100,415 pairs, 15.076 per cent disagreement, towards A 12.053, towards G 3.024, G-ban flip 1.260,
F-ban 3.540, E-ban 5.459. It is 2.336 points below the French headline and appeared nowhere in the
manuscript. It is now reported in Section 5.7 and is the winning tier-one cut on the French stock
basis, so the abstract carries 15.1 per cent for France and a rental-ban range of 1.3 to 5.5 per
cent rather than 1.4 to 6.8.

Section 3.3's claim that only the Netherlands publishes the calculation release is withdrawn, claim
10. ADEME publishes `version_dpe`, the paper's own STAGE0.md records its range as 1.0 to 2.6 in the
analysed subset, and `03_fr_build.py` carries it as `ver_h`. The corrected statement is that two of
the three registers publish a calculation release and only England and Wales does not, which is
also a sharper register-design point than the one it replaces.

## Verifier, material failure 5: the band scale

Confirmed. `09_nl_mutation_pairs.py` and `10_matched_inflow.py` use the twelve-category EP-Online
scale A+++++ to G while Methods 4.1 define a seven-category scale and a seven-by-seven matrix.
Recomputed: 9.932 per cent of Dutch first certificates carry an A-plus grade, 15 of the 122
headline disagreements are moves inside the A family, the seven-category headline is 24.153 per
cent (Wilson 20.401 to 28.350) against 27.540, and the seven-category existing-stock rung is 23.429
against 27.429. Both figures the verifier quoted reproduce.

We have taken the second of the two options offered and report both scales prominently, with the
seven-category figure as the one that enters the cross-register table and the abstract, and the
twelve-category figure kept as the native Dutch measurement. The threshold flips are unchanged at
6.55 and 7.22 per cent because neither boundary falls inside the A family, and we say so rather
than leaving the reader to wonder.

## Verifier, material failure 6: the ordering claim

Confirmed and withdrawn, claim 4. Recomputed from exact counts: Netherlands against France on the
published twelve-band scale is z -1.50 at p 0.134, with Wilson intervals overlapping across 28.81
to 31.88 per cent. Two additions the verifier did not have.

First, on the seven-band scale the Netherlands does sit nominally below France, z -2.85 at p 0.004,
so the failure is not simply that the difference is small. It is that the nominal separation does
not survive either uncertainty source this paper itself establishes: carrying the England and Wales
between-month component of 11.93 points takes the comparison to z -0.27, and the Dutch window's
within-window clustering puts the Dutch rate anywhere between 17.2 and 44.0 per cent. We report the
seven-band separation and then decline it, rather than quietly using the scale that gives the more
convenient null.

Second, the test has power at these sample sizes: it separates England and Wales from both others
at p below 1e-13. That is what makes the null result informative rather than merely underpowered,
and it is stated in Section 5.9.

## Verifier, material failure 7: the directional evidence for attack one

Confirmed and withdrawn, claims 5 and 6. Recomputed retentions from the England and Wales
within-method population: the coarse-geometry rung retains 42.37 per cent of the upward mass and
15.18 per cent of the downward mass, moving the A to G odds from 3.02 to 8.42; the fabric rung then
retains 24.99 per cent upward and 26.15 per cent downward, moving the odds from 8.42 to 8.05.
France at the corresponding rung retains 74.39 per cent upward and 77.07 downward, odds 4.50 to
4.34. The percentage-point asymmetry in Section 5.2 is an artefact of comparing movements on very
different bases, and the one rung with a real directional effect runs against the claim.

The replacement is a test that can fail. Applying the identical restriction to zero-elapsed-time
pairs, where accumulated renovation is impossible by construction, and requiring the relative
reduction there to be at most half the reduction on short-interval pairs: England and Wales gives
10.45 per cent against 37.79, a ratio of 0.277, which passes; France gives 50.90 per cent against
53.53, a ratio of 0.951, which fails. We report the French failure as a failure. The renovation
reading of the French surface match is withdrawn and the French restricted rate is reported as a
lower bound whose construction is not established.

We also accept the framing behind the finding, that attack one as pre-specified was close to
guaranteed to pass, since the matched strings are inputs to the same engine that produces the band.
Section 4.5 now says so in those words and states the placebo as the falsification test, with its
threshold fixed before the numbers are quoted.

## Referee points accepted beyond the verifier's list

Survey clock. R2's strongest objection reproduces exactly: 96,860 of 207,217 England and Wales
headline pairs share an inspection date and 3,635 have a negative survey gap; 97,810 of 117,624
French headline pairs share a visit date and 1,441 have a negative visit gap; the genuine
repeat-survey subsets disagree at 40.387 and 31.296 per cent with towards-G shares of 3.031 and
6.700. Section 5.5's statement that same-survey pairs never enter the headline is withdrawn, claim
11. We have not redefined the estimand on the survey clock, and the reason is stated in the paper:
the survey clock raises both headline rates, so redefining would raise the abstract's number, and
under the standing rule the lodgement-clock figure is the conservative one. What we have done is
label the estimand as a lodgement-clock quantity, report the survey-clock strata beside it, and
carry the survey-clock rates into the limitations as the repeat-survey quantity.

Same-day sorting artefact. R2's second point reproduces exactly. Among the 121,331 England and
Wales same-day pairs with an identical inspection date the share towards A is 0.000000, and among
the 208,537 French same-day pairs with an identical visit date it is 0.000000. The sort keys are
`uprn, day, insp_day, band, score, rt` and `key, day, vday, band`, so band ascending breaks the tie
and the better band is always first. Claim 7 is withdrawn. We confirm, and state in the paper, that
the headline is immune because it requires a lodgement gap of at least one day, and we have added a
determinism note that no tiebreak may be a function of the measured outcome.

Dutch release boundary. R3's point reproduces exactly. The 1,108 any-NTA-8800 pairs split into 738
cross-release at 68.293 per cent (Wilson 64.848 to 71.548) and 370 same-release at 26.216 per cent
(21.996 to 30.926); on the seven-band scale, 59.35 against 22.16. The 54.24 figure is the pooled
rate. Claim 11 is withdrawn and the corrected contrast, which is a ratio of 2.61 rather than
"roughly doubles", is carried in the abstract, Section 5.8 and Section 6.4. This correction
strengthens the register-design recommendation and we say so.

Dutch within-window clustering. R3's fourth point reproduces exactly: 169 pc4 clusters,
intra-cluster correlation 0.776, postcode 3076 supplying 78 pairs on one survey date at zero
disagreement and postcode 6651 a further 61 at 1.64 per cent, 31.4 per cent of the headline in
those two events. Dropping them gives 39.803 per cent, the unweighted cluster mean is 44.799, small
clusters disagree at 46.753, and a seeded cluster bootstrap of 4,000 replicates gives 17.211 to
44.016 per cent. The paper now carries the bootstrap interval as the Dutch interval and reports the
leave-cluster-out sensitivities.

Design-effect framing. R3's first point is largely accepted. The paper now reports the between-month
standard deviation as the transportable quantity, reports the detrended decomposition beside the
raw one, discloses the minimum-pair filter and its sensitivity (46.9, 49.6, 63.5, 100.3), and
corrects the abstract's attribution of the design effect 63.52 to the between-month ratio 62.52.

Conditioning on assessor concordance. R3's sixth point is accepted as a limitation rather than as a
reframing of the headline. The coarse-geometry rung alone removes 84.8 per cent of the towards-G
mass, so the restricted rate is an upper bound on instability conditional on the two assessors
having concorded about the published fields, and the within-method rate of 50.59 per cent is the
unconditional upper bound. Limitation nine now says exactly that, and Section 5.4 now reports that
the restriction retains 8.23 per cent of upward band-C crossings against 2.63 per cent of downward
ones, which is the same point at the boundary and runs opposite to what the earlier text implied.

Minor arithmetic. The Dutch E-or-worse flip is 6.55 per cent, quoted as 6.5 at one decimal rather
than the double-rounded 6.6. The 63.52 and 62.52 distinction is made. The French G-ban flip prints
as 1.57 in both Table 3 and Table 6 from the same 0.01575. The stale "both registers" and "two
countries" wording is swept where three registers are meant. The month counts in Methods 4.6 are
now 171 and 61 computed, 144 and 59 used, with both filters stated.

## Where the reviewers were wrong

Three items, recorded because the response should be as exacting about the reports as about the
paper.

First, the verifier's material failure 2 states that the corrected Dutch band composition shows "NO
over-representation of F" and gives "G 5.19 not 13.33", which is accurate arithmetic but is
summarised as though the over-representation claim collapses entirely. It does not. On the
corrected 443 pairs band G sits at 5.192 per cent against a register share of 2.669, which is 1.95
times the register, so the selection reading survives for the worst band on the scale and only the
F leg of it fails. The revised Section 5.8 restates the claim at that scope rather than withdrawing
it whole, and the arithmetic is in `results/redteam_fixes.json` under
`M2_netherlands_population_defect.band_composition_pairs_vs_register_corrected`.

Second, referee R1's third major point states that the matched-basis ordering under a uniform
reweighting treatment is "NL 51.3 > E&W 44.7 > FR 28.9, the Netherlands is HIGHEST, not lowest",
and referee R3 states that like-for-like reweighting gives "England and Wales 44.67, France 28.90
and Netherlands 29.18, the Netherlands is above France, so the France/Netherlands ordering
reverses". R1 is reading the 51.34 per cent figure that the NaN defect produced on 90 pairs, so
that inference is built on the same bug R3 diagnosed. R3's own figure is right on the twelve-band
scale, but the comparison is still not like-for-like, because 29.18 is a twelve-band rate set
against seven-band rates. On the commensurable seven-band scale the register-reweighted Dutch rate
is 24.698 per cent, below the French 28.90. We do not use that to reinstate an ordering in the
other direction, because the same clustering and between-month objections apply; the point is that
neither referee's proposed re-ordering is established either, and the correct conclusion is that no
ordering is identified.

Third, referee R2's fifth major point lists the pre-registered one-year interval among the
least-favourable-rule breaches, on the ground that SPEC.md fixes the headline at twelve months and
that the one-year cut gives lower numbers that were never carried. The direction of that finding is
right and it is now implemented, the one-year window being the winning tier-one cut on several
quantities. But the characterisation of the deviation as undisclosed is not accurate: Section 5.7
and Table A3 report the one-year variant, its rate, its interval and its overlap with the headline
in the round-one manuscript. What was missing was not the disclosure but the rule, which is the
narrower and correct criticism, and it is what we have fixed.

## What did not change

The measurement. Every descriptive count reproduces: 5,283,737 England and Wales consecutive pairs,
137,915 same-day, 1,763,705 at 1 to 730 days; 555,551 French pairs, 218,618 same-day, 294,539 at 1
to 730 days; the England and Wales headline at 207,217 pairs and 31.470 per cent and France at
117,624 and 17.412 per cent; the transition matrices, Cohen kappa 0.574, the Bowker and
Stuart-Maxwell statistics with df 20 and 6, and all the retrofit and score-drift probes. The
verifier's own leave-one-year-out check gives 30.21 to 32.74 per cent for England and Wales against
the 31.47 headline. The finding that the label does not reproduce itself, and that the residual is
directional and lands on statutory boundaries, is not in doubt and is not what this revision is
about.
