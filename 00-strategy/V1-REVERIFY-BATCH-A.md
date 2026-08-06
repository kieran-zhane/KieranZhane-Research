# Batch A reverification to protocol v2

Recorded 2026-08-06. Nine papers recorded as submission ready, reverified to `ADVERSARIAL-PROTOCOL-V2.md`. Companion to `WAVE3-V2-OUTCOME.md`.

## The result

Nine of nine return ready = false. None can go into a portal as written. Seven drop a rung; two (UK-15, UK-M2) keep their target only conditional on a rewrite not yet done. Across 140 adjudicated claims: 48 certified (34.3 per cent), 44 untested because the attack could not discriminate (31.4 per cent), 48 withdrawn (34.3 per cent). Eighty-one changes are required. Wave 3's pattern, on papers that were supposed to be finished.

## 1. The nine

Verdict: Not ready, all nine. Counts: certified / untested / withdrawn.

| Paper | Counts | Headline status | Honest ladder |
|---|---|---|---|
| UK-15 heat pumps | 5 / 5 / 4 | Both arms weakened, a third sentence overturned; numbers reproduce | Energy Policy post-rewrite only, then Ecological Economics |
| UK-17 DRO fee | 5 / 4 / 3 | Arithmetic exact; envelope and persistence fail | Fiscal Studies, then J Financial Stability. Not JBF |
| UK-19 IFRS 9 | 7 / 6 / 5 | Qualitative claim survives; the 0.318 endpoint false | J Banking and Finance, then JFI or IRFA. Not JFS |
| UK-22 zombie queue | 6 / 4 / 8 | 7.44 per cent weakened; 4.17 per cent withdrawn | Utilities Policy, then Energy Economics. Not Energy Policy |
| UK-16 arrears | 4 / 5 / 7 | Recorded headline wrong on its face; both floors wrong | J Housing Economics or IJHP; JOS if repitched. Not JFS |
| UK-M1 conformal | 4 / 5 / 5 | Phenomenon larger than reported; both distinctive clauses fail | JORS, or IJF if reframed to shift detection. Not EJOR |
| UK-M2 CreditShift | 6 / 4 / 6 | Split rule faithful; frame not regenerable; "boundary" empty | IJF after repairs, else J Forecasting or Scientific Data |
| UK-M3 XAI battery | 5 / 5 / 6 | Numbers exact, causal attribution falsified | Decision Support Systems or ESWA. Not EJOR |
| UK-M4 multistate | 6 / 6 / 4 | One constraint false as written; positive result wider | J Forecasting or IRFA, J Credit Risk floor. Not IJF |

## 2. What must change

**UK-15.** The smallest supportable equivalence bound is 0.0329, not 0.0255. Restate the value gradient as dwelling size: price per square metre gives -0.0051 (-0.0258 to +0.0127), floor area alone removes 84.3 per cent. Drop the unidentified gas-and-rurality attribution. Surface the tenure-unknown block, 2,693 adoptions at +0.1517, 34.1 per cent of the headline and shown nowhere. Add three figures and an independent read.

**UK-17.** Keep 9,090.9 excess orders, +24.68 per cent, 758 a month. Delete the envelope: the derived 390-cell space runs 4,100 to 16,462, one cell cannot reject zero, and the 2,605 floor comes from a fifteen-month window with five residual degrees of freedom against ten parameters. Persistence is specification-dependent: 804 linear, 327 cubic with an interval covering zero. Attack C3, C4 and C6 admissibly before reconsidering JBF.

**UK-19.** Withdraw "the least favourable cut leaves 0.318": eight cells retaining 79 to 101 banks fall below it, five below 0.230. Report 0.108 to 0.865, every figure an upper bound on discretion, publish the deletion curve, add a rank-based persistence statistic; the out-of-time correlation carrying "style" breaks on nine deletions.

**UK-22.** Withdraw 4.17 per cent outright. Carry 7.44 per cent with its dependencies: 132 developers, 5.25 per cent without the five largest, 3.37 per cent on the narrow thin set, 0.11 to 15.40 per cent across the 9,720-point detector space. Repitch as measurement and sensitivity; A7 removes the registry-screen-as-instrument claim.

**UK-16.** "2.55 to 3.82 across cuts" is not a cut range; published regulated cuts run 2.554 to 7.513. Restate the pooled 3.82 against 0.98 with its quasi-Poisson interval, and say plainly that the 2016 Q1 second-charge perimeter move, 12.3 per cent of the post-move regulated denominator, blocks the 2009-to-2025 read. Report the 2.18 regulated and 0.69 attacked floors. Lead with the measurement finding, as UK-37 did.

**UK-M1.** Run the marginal-coverage figure the paper quotes but never computed, and stop quoting another predictor's numbers. Correct 14 to 45 points down to 13 to 35, flagging the 44-point COVID cell as forbearance-confounded. Report Table 4b's 0.858 at 60 months. Demote the mechanism to an open question until a control that can return concept shift exists.

**UK-M2.** Cheapest list in the batch: pin three parameters and the sampler stream, fix one line in `SPLIT_RULE.json`, restate four over-quantified sentences. The frame-preparation gap is existential, since the reusable artefact is the contribution. Promote the A1 within-regime placebo into section 5.1.

**UK-M3.** The empirical headline is falsified, not weakened. Lead with the decomposition: 0.429 of recourse removed at the crisis retrain against 0.70 to 0.94 at within-calm vintage boundaries, none under a base-rate shock. Replace the recourse statistic; the current one cannot tell a signal-free model from a refit.

**UK-M4.** Correct the positive result to 0.742 to 0.872 over all eighteen cells and print the grid. Delete the pre-2014 one-month forbearance claim. Mark the estimator-artefact spread overturned on the withheld cells and the calibration claim metric-scale dependent. Replace the withdrawn support constraint with the population run-length evidence.

## 3. The shared backbone

Yes, the defects propagate, by construction rather than coincidence.

The four share `_shared-credit-data/code`, where the regime label is a function of one variable: `assign_regime(orig_year)` in `gse_freddie.py`, documented as "Map origination year -> ordered categorical regime label". Regime is a bin of origination year. Every "macroeconomic regime boundary" in UK-M1 to UK-M4 is therefore also an origination-vintage displacement, and nothing computed across one separates the two without a within-regime placebo. Two of the four ran that placebo and both came back against the paper. UK-M2: three origination years inside `pre_gfc` produce more decay than the smallest real boundary in 7 of 10 cells. UK-M3: every within-calm vintage boundary destroys more recourse than the crisis retrain, and a base-rate shock destroys none. Same instrument, same data, same answer, independently.

UK-M1 has not run it, and its central claim is what the placebo attacks: coverage collapse "across every regime boundary". Its covariate-shift mechanism is the same object from the other side, a shift in defaulters' features across a vintage bin. Treat it as at risk.

Second channel. UK-M4's false pre-2014 forbearance claim is a calendar field-availability artefact, and UK-39 established on 2.8 billion Freddie loan-months that the population onset is a backfill horizon, not a schema date. Fields are backfilled on calendar time and regime bins are cut on calendar time, so schema events sit inside regime boundaries in all four, and a feature shift measured across one may be a schema event. Untested in all four.

Third, cheapest. UK-M2's frame-preparation step cannot be regenerated from its shipped artefacts. All four rest on the same licence position, that code rebuilds the panel from the reader's own download. If that build is unpinned for UK-M2 it is unpinned for the rest, and the other three are unchecked. The programme's strongest-grounded output has its most correlated exposure: regime equals vintage bin sits under all four headlines and has already failed twice.

## 4. Did the red team do real work?

No, not measurably. The four with no independent read (UK-15, UK-17, UK-19, UK-22): 23 certified, 19 untested, 20 withdrawn of 62 claims, 37.1 per cent certified and 32.3 per cent withdrawn. The five that had one (UK-16, UK-M1 to UK-M4): 25 certified, 25 untested, 28 withdrawn of 78, 32.1 per cent certified and 35.9 per cent withdrawn. The red-teamed papers did worse on both, by 5.0 and 3.6 points.

This does not show the red team was harmful, and nine papers across different subject matter is not a clean experiment. It shows a three-referee read added no detectable protection against the v2 gate, consistent with wave 3: reviewers who see results judge whether the argument persuades, not whether the attack could have failed. The four flagged as one gate short were not the weak ones. A red-team folder is not evidence of verification.

## 5. Implications for batch B

Batch B's nine are not safer and may be worse: built earliest under v1, and carrying red-team folders section 4 shows carry no information. Across eighteen papers verified to v2 the base rate is zero survivals as designed. Plan on roughly a third certified, a third untested, a third withdrawn, and expect a shared-infrastructure defect of the section 3 kind, since UK-01a, UK-02, UK-07, UK-08 and UK-11 draw on common address, register and panel builds. Sequence by shared dependency and verify each shared build once, not nine times.

## 6. What this means for the doctorate

The shelf did not hold. Eighteen papers verified to v2, none submittable as designed, zero submitted, zero published, first decisions six to eighteen months out. Nothing is in review or in press, and this batch removes the assumption that thirteen finished manuscripts were in hand. Exeter's route requires published works; the count is zero.

Three things follow. First, the fastest route to a published work is the paper needing least repair, not the one with the best target: UK-17 (one envelope restated, one sentence rewritten) and UK-M2 (documentation, a JSON line, four sentences). Get those two into portals this month. Second, accept the ladder drops; each followed an adjudicated failure on a stated contribution, and the old rung buys a desk reject. Third, run the UK-M1 placebo before anything else in the quartet moves; if it returns what UK-M2 and UK-M3 returned, the four strongest papers share one falsified construct, better found here than in a referee report.

Stop calling anything submission ready that has not passed a v2 pass. That phrase is what made this batch a surprise.
