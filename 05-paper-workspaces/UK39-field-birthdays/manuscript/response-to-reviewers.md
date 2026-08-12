# UK-39: response to the adversarial adjudication (protocol v2)

This document replaces the earlier rounds' response letter. It records how the
manuscript now titled "Structural Breaks with Birthdays: Manufactured Regime
Change, Backfill Horizons and a Degenerate Break Test in Administrative
Registers" responds to the protocol v2 adversarial adjudication of 6 August
2026 (register: attacks/ATTACK-REGISTER-V2.md; run record: attacks/V2-RUN.md;
results object: results/v2_results.json), which is this programme's internal
refereeing instrument. The earlier response letter documented red-team rounds
one and two; its material corrections are preserved in the red-team corrections
section of RESULTS.md and are not relitigated here.

## 1 What the adjudication did

The adjudicators reduced the paper's record to twelve registered claims and
attacked each once, with falsification thresholds fixed in advance and two
synthetic controls per attack, one in which the claim is false by construction
(the attack must return OVERTURNED) and one in which it is true (it must return
SURVIVES). An attack returning the same verdict on both controls is
inadmissible and its claim is reported as untestable. Eleven of the twelve
attacks were admissible. The verdicts, read mechanically:

| Claim | Subject | Verdict |
|---|---|---|
| C1 | three-register manufactured shift against witnesses | SURVIVES |
| C2 | the 2014-01 onset is a calendar backfill horizon | SURVIVES |
| C3 | population history alone misdates documented events | WEAKENED (two of four registers, not three or more) |
| C4 | silent mid-version births in the French register | OVERTURNED |
| C5 | Dutch retirement completeness | OVERTURNED |
| C6 | the method stamp resolves undocumented movements | INADMISSIBLE (untestable) |
| C7 | the break test is degenerate for step-from-zero series | SURVIVES |
| C8 | forecasting cost of the naive reset is a null | SURVIVES (informative null) |
| C9 | mortgage-application schema census | WEAKENED (at least 68 new names, not 80) |
| C10 | the chronology is a documented citable appendix | OVERTURNED |
| C11 | the union repair is a validated same-construct join | OVERTURNED |
| C12 | the lifecycle screen can be mechanised | OVERTURNED |

Under the register's pre-fixed paper-level rules, two or more overturned
supporting claims withdraw the supporting census (four were overturned), and an
overturned integrity claim (C10) is a withdrawal, not a revision. The paper
that survives is the three demonstrations, the backfill-horizon result, the
weakened dating claim, the degeneracy result, the null and the weakened schema
census, and the manuscript was rebuilt to assert exactly that set.

## 2 How the manuscript changed

1. Retarget. The register records that the forecasting leg is now a null and
   recommends the Journal of Official Statistics, with Data and Policy as the
   alternative. The manuscript is rewritten as a measurement and data-quality
   paper for that readership; the forecasting section is one certified null
   (manuscript Section 3.7), not a contribution claim.
2. The demonstration table shrinks from five rows to three (manuscript Table 1),
   the three registers in which the witness design identifies a true change of
   zero: certificate +71.21 against -1.89, French +97.86 against -1.51, Dutch
   +99.34 against -1.33 percentage points, gaps 69.32, 96.35 and 98.01. The
   mortgage-performance and mortgage-application rows of the earlier table are
   withdrawn as demonstration rows; their certified content appears instead as
   the backfill-horizon result (Section 3.2) and the schema census
   (Section 3.8).
3. The backfill-horizon result is restated on the adjudication's rebuild: all
   107 vintages streamed (2.8 billion loan-months), 60 pre-2014 vintages, one
   first-populated month, loan ages 3 to 180 months, slope 0.00; over all 107
   vintages 48 distinct months and slope 4.93, printed so the restriction is
   visible.
4. The dating claim is weakened to its certified form: population history alone
   misdates the documented event in two of the four registers with monthly
   pre-event history (certificate and mortgage-performance, the two whose
   events are backfilled), under the attribution least favourable to the claim;
   the inclusive attribution, under which no register passes, is printed beside
   it (Section 3.3).
5. The degeneracy of the break test is promoted from an unexamined property to
   a certified claim with its own attack: r = 1.000000 exactly in the three
   step-from-zero registers, 0.65 in the mortgage register, so no break-test
   inference appears anywhere in the manuscript and the permutation p and
   Bonferroni apparatus of earlier versions is withdrawn (Section 3.4).
6. The null is reported with its power arithmetic: RMSFE +10.58 per cent,
   Diebold-Mariano 1.19 against 1.645, minimum detectable effect 14.78 per cent
   at 80 per cent power (Section 3.7). No cost figure of any size is claimed.
7. The schema census is weakened to its certified floor: at least 68 new field
   names under every one of three normalisations (88, 74, 68; winning rule
   N-c), with disappearing names 67, 53 and 35 (Section 3.8).
8. The limitations section (Section 6) lists every withdrawal with the numbers
   that produced it, every untestable claim, and every design limit, as the
   programme requires.

## 3 The production condition: event dates

The adjudication's A10 found that no chronology row carried a verbatim quote or
document date (q = 9 of 9) and that the workspace contradicted itself on the
certificate register's property-reference date (d = 2). The condition set for
submission was: cite every event date inline to a primary release document and
resolve the contradiction, or say plainly which dates cannot be sourced.

Closed as follows, in manuscript Section 2.2:

1. UPRN addition, November 2021. Primary source retrieved directly on
   12 August 2026: the MHCLG open-data service's change log, whose November
   2021 entry reads verbatim "UPRNs (Unique Property Reference Numbers) were
   added to the data". The two workspace records that said November 2020
   (SPEC.md and STAGE0.md) now carry dated corrections against that source.
   No account of how the error arose is offered anywhere in the package,
   because none can be sourced: the same change log carried three dated
   entries when it was retrieved, the nearest earlier one being September
   2020, verbatim "EPC data was migrated to a new register", and none of
   them falls in November 2020.
2. Regulation C effective date. Verbatim from the Federal Register DATES
   section of 80 FR 66128: "This rule is effective on January 1, 2018".
3. French re-versioning. The arrete of 31 March 2021, JORF of 13 April 2021,
   Legifrance record "Entree en vigueur: 1er juillet 2021".
4. Dutch switch. RVO, verbatim: "Per 1 januari 2021 is de NTA 8800 van kracht".
5. Freddie releases. Cited to the register's own Release Notes document with
   URL and retrieval dates; the host rejects plain programmatic fetches, so no
   verbatim quote is reproduced, and the manuscript says so rather than
   paraphrasing one into existence. The release entries were confirmed by
   parsing the retrieved PDF at reference verification.
6. The one date without any retrieved primary release document is the DAY of
   the certificate go-live. The manuscript states this plainly, uses month
   precision (2014-12), which all three certified dating rules reproduce from
   the register itself, and labels the practitioner notice that carries the
   8 December 2014 day as a secondary source.

The chronology JSON is no longer offered as a citable appendix (C10 withdrawn);
its one superseded count (the mortgage-application event row) has been
regenerated to the certified figures.

## 4 Withdrawals, itemised with the numbers that killed them

1. Withdrawn: the silent-birth census (C4). Five candidates from 215 queryable
   fields; two survive the composition control inside the modal building type;
   the claim required at least five. The two surviving births are reported as
   facts, not as the census.
2. Withdrawn: Dutch retirement completeness (C5). The retired index is
   populated on 49.16 per cent of old-method certificates against the claimed
   95, and 0.00 per cent of new-method ones; the tabulation reads the field and
   not the stamp (the witness class is populated on 98.31 per cent of
   new-method certificates).
3. Withdrawn: the union repair as validated (C11). The union series is flat at
   the seam (-1.51 points), but the two generations' medians diverge by up to
   0.305 of the old median on the transition months (worst month August 2021,
   53.65 against 70.0 square metres), against a 0.15 threshold; outside those
   months the design cannot bound the divergence at all, and the manuscript
   says so instead of offering a vague bound.
4. Withdrawn: the mechanised lifecycle rule (C12). The registered rule
   classifies 27 of 32 columns as lifecycle against a coded set of 5, a
   symmetric difference of 24; the rule fires on every column present from each
   vintage's first month and does not mechanise the judgement.
5. Withdrawn: the chronology as a documented citable appendix (C10), as in
   Section 3 above.
6. Withdrawn or superseded from earlier rounds and not reinstated: the
   five-register demonstration framing; the permutation p-values and Bonferroni
   arithmetic; the HAC Wald statistics as break evidence; every forecasting
   cost figure; the 59-births and at-least-80 name counts; all novelty and
   priority claims.

## 5 Untestable claims, reported as such

The documentary upgrade-born classification (no computation can contradict a
release-note reading); the method-stamp resolution claim C6 (its attack could
not separate its controls because the register's undocumented-movement set is
empty: all 23 movements of 5 points or more sit within one month of the single
documented event); and the general construct equivalence of the two French
floor-area definitions (testable only on the transition months, where it
failed). Each is named in manuscript Section 6.3 rather than assumed.

## 6 What remains open

The break-coincidence census rate (the project's original second research
question) remains uncomputed and unclaimed. The Fannie Mae sibling register
remains a user-side unblock. The certificate go-live day remains sourced only
to a secondary notice. These are stated in the manuscript's limitations and
none is load-bearing for the certified claims.
