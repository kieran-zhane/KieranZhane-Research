# Response to reviewers

Three referee personas were run against the manuscript before submission: R1, a data-infrastructure editor who cares whether the artefact is usable and honestly described; R2, an applied economist who will attack the identification and the inference; and R3, a French administrative-data specialist who knows SIRENE, GASPAR and BODACC well enough to catch a register error. Every point they raised is recorded below with what was done about it, including the points that were conceded rather than answered.

## R1, data infrastructure

R1.1 The paper claims to release a build, but a build is only a deliverable if a reader can tell what is in it and what was thrown away.

Conceded and addressed. Appendix B now gives the full construction ledger from the 43,700,154-row census to the 22,294,044-row universe, naming every exclusion and its count: no commune code (367,493), missing creation date (3,417,249), closure date missing or after the vintage (526 in total) and rows closed before 2021 or created after 2025 (17,620,842). The missing-creation exclusion is the one a reader should worry about, at 7.84 per cent of census rows, so Appendix B also records what it removes: every such row is a closed establishment, the median closure date is 1988-12-19, and only 64 are alive at the window start.

R1.2 What exactly is the address distinction, and is it stable enough to be worth a reader's time?

Section 3.2 names the two fields in the register's own vocabulary and Section 5.1 reports the distinction as a band over an enumerated grid rather than as a point. The grid is a 2 x 2 x 3 factorial of no-seat handling by stale-code handling by cohort, all twelve cells printed, giving 10.469 to 11.336 per cent for the share whose seat commune differs and 2.730 to 4.077 per cent for the share whose seat lies inside the control set. The claim that these shares exceed fixed floors of 8 and 3 per cent is reported as overturned, because the flood-2022 cohort puts 2.730 per cent inside the control set.

R1.3 The abstract promises a negative result, which is unusual. Is it framed so a reader can use it?

Section 6.2 states the operational version: a study reporting an address bias as the difference between two address conventions is reporting a quantity whose expected size is set by the share of rows reassigned, and it should be tested against a reassignment null before it is called a bias. The test needs only the register's own reassignment share, which is Table 3.

## R2, applied economics

R2.1 A commune-level binary treatment against establishment outcomes is far too coarse to identify anything. Why should anyone believe this design?

Conceded in full, and it is now the paper's position rather than a limitation buried at the end. Section 6.1 gives three measured reasons a certification register cannot identify effects: certification is requested by the commune and granted on a severity finding, so exposure is selected on damage; ever-certification is near-universal at 88.08 per cent of establishments, so there is no untreated population and the residual of 501 communes holding 2.53 million establishments is metropolitan and unrepresentative; and the refusal record that would supply the missing margin is not published. The paper accordingly makes no causal claim anywhere.

R2.2 The nearest French study finds a positive survival effect. A null here looks like a failure of power or of design, not a finding.

Agreed, and the paper does not report a null as a finding. Section 2.1 states that the substantive arm is occupied and that the neighbouring study's own mechanism results, effects concentrated in intense week-long events and spillovers into neighbouring communes, both predict that a design of this shape would estimate toward zero. The insolvency estimate that an earlier draft carried has been retired, and Section 6.5 records that it was dropped because its attack failed its own claim-true control, not because the number was inconvenient.

R2.3 Your robustness table has six rows. That is not robustness.

Agreed, and this is now Section 5.4. Rather than adding rows by hand, the specification space was derived from the estimation code by static inspection, which yields seven dimensions and a product of 1,440 cells, of which 672 are inadmissible under two written rules and 768 are admissible and were all evaluated. The six-cell grid spans -2.4547 to +2.1838 per 1,000; the derived space spans -24.9817 to +25.3755. A one-at-a-time walk through the base cell reaches 13 of the 768 cells and understates the top of the range by 24.5439. Of the 768 cells, 68 exceed the reference of +7.35 that the six-cell verdict cleared, so the manuscript states the closure margin as a bound on six named cells and as an envelope over the space, and never as a bound across specifications.

R2.4 Are the intervals honest? Firm-level events clustered at commune level will be understated.

Both schemes are reported side by side in Table 5. On this margin the firm-cluster intervals are narrower than the commune-cluster ones, which is the opposite of the usual direction and is stated as such: closure risk here is more strongly clustered by commune than by firm. The envelope's intervals are commune-cluster and the envelope reproduces the frozen base-cell interval to an absolute difference of 0.000e+00, which is what ties its machinery to the pipeline's.

R2.5 Exclusion rules in a derived specification space are where the bodies are buried. What did you exclude?

Two rules, both stated in Section 5.4 with their reasons. The pre-period windows are excluded because they end before the post window opens, so a cell on them measures a placebo rather than the post-window margin. The department purge for the drought-2022 cohort is excluded because it leaves 483 control communes against the attack's own declared floor of 2,000. No cell was excluded for being unfavourable, and both full-space extremes are in fact at cells that are unfavourable to the paper's earlier position.

## R3, French administrative data

R3.1 SIRENE closure dating is notoriously administrative. Have you looked at what your closure outcome actually contains?

This is the best point in the three reports and it produced a new section. Section 5.5 reports that SIRENE dates between 7.98 and 33.57 per cent of a year's establishment closures onto 31 December, with the largest single day in the panel carrying 507,391 closures, and that annual recorded closures run from 1,047,521 in 2022 to 1,511,641 in 2024. The section also states the consequence for the design: because every window is dated from one stock vintage, a window boundary is an out-of-time displacement as well as a date, and a claim about a period is partly a claim about the vintage that recorded it. No cell is deleted on that account; the point is reported.

R3.2 The GASPAR export contains grants only. If you are treating certification as exposure you must say what is missing.

Section 3.5 and Appendix D record that the eight member files carry certification grants only, with no decision, refusal or non-recognition field, re-pinned against the frozen vintage by sha256. Section 6.5 is explicit that this is a fact about what the register publishes rather than a claim the paper retracted, and the two are deliberately not conflated.

R3.3 Roughly a fifth of establishment rows will not carry a NAF revision 2 code, which matters if you match on sector.

Correct and recorded: 78.26 per cent of rows carry a code under NAF revision 2 and 21.74 per cent fall in the residual section X, which is a matching cell in its own right rather than a dropped group. Appendix B carries the figures.

R3.4 BODACC does not go back to 1982. Do not let the reader think the insolvency series is forty-four years long.

Agreed. Section 3.4 states that portal depth begins in 2008 and that any insolvency estimand built here is a 2021 to 2025 object, and that 93.13 per cent of initial notices carry a parsable registration number, so the estimand would be registered-entity insolvency. The insolvency arm is retired in any case.

R3.5 Paris, Lyon and Marseille arrondissement codes break naive commune joins.

Handled inside the enumerated grid rather than by a single choice: the stale-code handling dimension of Section 5.1's factorial is exactly the arrondissement and absent-code question, and both handlings are printed for all three cohorts. The bands quoted in Table 3 span both.

## What the referees did not move

R2 pressed for an intensity split using the event duration fields, on the ground that a diluted binary treatment cannot be informative. The point is right and the paper does not resist it, but running it would produce a substantive estimate of exactly the kind the adjudication removed, and adding one now outside the registered protocol is not admissible. It is noted in Section 2.1 as the reason a design of this shape should not expect to recover the neighbouring result, and it is left to a study built for it.
