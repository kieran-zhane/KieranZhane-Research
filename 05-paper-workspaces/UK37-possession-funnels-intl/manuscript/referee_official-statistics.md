# Referee report

**Manuscript:** A Published Contrast That Cannot Be Read: Dispersion Rather Than Thin Counts in an Official Arrears and Possessions Table, and a Documentation-First Restriction Procedure

**Journal:** Statistical Journal of the IAOS

**Referee background:** official statistics production and quality frameworks

**Recommendation: major revision**

---

## 1. Summary and general assessment

The paper takes a ratio a reader would form from two sections of a published regulatory table, shows that the ratio straddles a documented definitional change, and then shows that even after the contaminated window is excised the surviving evidence cannot support an interval narrow enough to decide anything. The binding constraint is identified as dispersion rather than thin counts, and the paper supplies a screening statistic computable from a published count series alone.

I want to be clear at the outset that I think this is a real contribution and that the journal should want it. Three things in particular are better than most of what I referee. First, the central observation is genuinely useful to producers and I have not seen it made this way in print: the quantity that decides whether a published ratio can be read is the one quantity a levels-and-counts table never prints, and a reader auditing a headline ratio for small numbers is running the wrong check. Second, the evidential discipline is exceptional. Weakened claims are labelled weakened in every place they appear, negative results sit in the body rather than in a supplement, and section 2.7 prints a statement against the authors' own interest that most authors would have buried. Third, the paper refuses the interpretive claim about conduct regulation cleanly and repeatedly, and I am not going to ask for it back.

I ran the manuscript against the results object and the certification record. The arithmetic reproduces. I re-derived the headline contrast from Table 1 at 5.696531, the carrying factor at 1.230769, the standard error at 0.786018 from the reported dispersion and inverse count sum, the Poisson-only comparison at 0.0470, the dispersion allowance at 18.132, and the bound ratio as exp(3.92 x 0.786018) = 21.78. The withdrawal sweep is clean: I found no withdrawn figure or phrase in the text, the two apparent hits on "661" are inside DOI strings, "0.41044" appears only inside the mandatory statement where it is permitted, and the bare name of the screening statistic never appears unsuffixed. House checks pass: no em dashes, no en dashes, British spelling, references sequential in first-appearance order, abstract at 199 words against the journal's 200-word cap, five keywords against the journal's four-to-five requirement.

What holds the paper back is not its evidence but its description of that evidence, and in two places its fairness to the producer. My major points below are all repairable from material already in the results object, without a single new computation. I am asking for major revision rather than minor because points 1 to 3 change what two claims may say, not merely how they are worded, and because point 3 touches the title, the abstract and section 3.1 together.

---

## 2. Major points, ranked by how much they threaten the paper

### Major 1. The screening panel does not support the generalisation section 4.2 draws from it, and in a large minority of its rows it says the opposite of the paper's thesis

This is my most serious point because it threatens the paper's second-most-prominent claim.

Section 4.2 is headed "The condition is not peculiar to one table" and argues:

> "The screening primitive is reportable only as a count: 245 of 245 computed published series fail the width floor, with 222 of them unable to pass at any dispersion. ... It is also, on the evidence assembled here, the constraint that decides: as section 3.7 records, it is the width floor and not the denominator floor that fails, and no series in the panel is rescued by the counts it carries."

Two problems.

First, the panel is not the cross-publisher evidence the section implies. Section 2.8 lists five sources without saying how the 245 rows distribute across them. From the results object, 213 of the 245 computed series come from a single publisher, the Ministry of Justice, and 209 of 245 are court-grain rather than national-grain. Only 13 rows are national-grain, which is the only grain at which the paper's own demonstration operates. "Not peculiar to one table" is therefore true in a weak sense and misleading in a strong one: the count is dominated by one publisher's sub-national court series. The section heading and the sentence "the condition is common rather than exceptional" in the Conclusion both need to be re-scoped to what the panel actually contains.

Second, and worse, the paper's own certified figure implies that in a large minority of panel rows thin counts do bind. Section 3.7 states, correctly, that "the width floor is the sole failing floor for 146 of the 246 rows read". The complement is 100 rows in which the width floor is not the sole failure, that is, in which some other floor fails as well. I checked the object and those 100 rows are event-floor failures: 100 of the 245 computed series carry a minimum endpoint-year total below the event floor of 25. That is 41 per cent of the panel. For those series, thin counts are a real and additional constraint, which is exactly the diagnosis the paper spends section 3.5 and section 4.1 distinguishing itself from.

Nothing here contradicts a certified claim. The 146-of-246 figure is certified and the complement follows from it arithmetically. But the paper currently reports the certified numerator and leaves the complement silent, and the reader of section 4.2 comes away believing the panel generalises "dispersion rather than thin counts" when for 100 of its rows both constraints bind.

**What would fix it.** In section 2.8, give the panel's composition by publisher and by grain. In section 3.7, state the complement explicitly: the width floor is the sole failing floor for 146 of the 246 rows read, and in the remaining 100 a second floor fails as well. In section 4.2, re-scope the heading and the claim so that the generalisation is about the width floor failing everywhere, which is what 245 of 245 licenses, and not about dispersion rather than counts being the universal diagnosis, which the panel does not license. The sentence "no series in the panel is rescued by the counts it carries" is technically true and rhetorically inverted; consider replacing it with a statement that no series in the panel passes the width floor, and that in a substantial minority the counts are thin as well.

### Major 2. The 222 and 23 split is computed on a third statistic, not on either of the two the paper declares

Section 2.8 sets up a rule and then breaks it. The rule:

> "A second column, `H_screen_at_phi_min_grid`, is the same headroom evaluated at the minimum of the dispersion grid rather than at the screening dispersion... The two are separate statistics and are never interchangeable; the screening counts reported below are on `H_screen_at_phi_min_grid`."

Section 3.7 then reports:

> "245 of 245 computed published series fail the width floor, with 222 of them unable to pass at any dispersion and 23 retaining the arithmetic capacity to pass."

The 245 is indeed on `H_screen_at_phi_min_grid`; I confirmed all 245 computed rows sit below 1 on that column. The 222 is not. I reproduced it as the count of rows whose headroom at Poisson dispersion falls below 1, which is a third quantity, evaluated at a dispersion of 1 rather than at either the screening dispersion or the grid minimum. The certification says as much, describing 222 as "the number of computed rows whose screening headroom at Poisson dispersion is below 1".

This matters more than a normal labelling slip because the paper has made the non-interchangeability of these statistics an explicit methodological commitment one page earlier, and because the phrase "unable to pass at any dispersion" is doing real interpretive work in the abstract, section 3.7, section 4.2 and the Conclusion. A referee who did not check the object would take "at any dispersion" to mean "at the most favourable cell of the dispersion grid", which is the grid minimum, which is not what was computed.

**What would fix it.** Name the third quantity in section 2.8 alongside the other two, define it as headroom evaluated at Poisson dispersion, and say in section 3.7 which column each of the three numbers is on. "Unable to pass at any dispersion" is then defensible, because Poisson dispersion is the arithmetic floor, but it should be written as "unable to pass even at Poisson dispersion" so the reader knows what bound is being invoked.

### Major 3. The diagnosis is unfair to the publisher in its central verb, and the paper contradicts itself on the point

The title, the abstract and section 3.1 all say the table asserts the contrast:

> "A published FCA and Bank of England table, MLAR sheet 1.7, asserts a regulated against non-regulated compression contrast of 5.6965 on possessions per arrears case over 2009 to 2025."

It does not. The publisher publishes item 29 and item 5, by book and by quarter. The contrast is a ratio of ratios of ratios that no row of the return contains and that the publisher nowhere states. The paper knows this and says so twice, at line 22 of the Introduction, "A reader who sets one book's change in possessions per arrears case against the other's over 2009 to 2025 obtains a compression contrast of 5.6965", and again in section 3.1, "The contrast is the quantity a reader of the table would form". Section 3.1 therefore contradicts its own opening sentence within four lines.

I raise this under fairness rather than under style because it is the difference between a paper that says a producer published a misleading number and a paper that says a producer published sound components from which a natural and widely drawn comparison cannot be sustained. The second is the paper's actual finding, it is more interesting, and it is the one a producer will accept. The first will get the paper an angry letter from the FCA and the Bank, and the letter will be right.

I checked whether "asserts" is load-bearing in the certification. What is certified is the quantity 5.6965 and its provenance, not an attribution of an assertion to the publisher. Changing the verb costs no certified figure.

A second fairness problem sits beside it. The paper invokes the Code of Practice for Statistics twice, at line 32 and in section 4.3, as a normative standard the producer has not met. But the paper never establishes that the Code binds this output. MLAR is a regulatory return completed by firms under the FCA Handbook and published jointly with the Bank; whether the resulting statistics are accredited official statistics, and therefore whether the Code applies as an obligation rather than as good practice, is not stated anywhere in the manuscript. A national statistical office referee will notice immediately, because the distinction between an accredited official statistic and a regulatory publication is the distinction that determines who may be held to the Code. If the Code applies, say so and cite the accreditation. If it does not, cite the Code as the relevant standard of good practice rather than as a requirement the producer has failed.

**What would fix it.** Replace "asserts" throughout with a formulation that puts the arithmetic where it belongs: the table's published rows yield, or a reader comparing the two sections obtains. Retain 5.6965 unchanged. Then add one sentence in section 2.1 stating the publication status of MLAR and adjust the two Code invocations to match.

### Major 4. The definitional change is never named, so no producer can recognise the practice being described

The paper's documentary limb rests entirely on unnamed events. Section 2.3 gives dates and nothing else:

> "with the first documented window moving change at 2016Q1, the last at 2016Q3, a publication lag buffer of 6 quarters and endpoint years 2016, 2017, 2020 and 2021 excluded."

Section 4.1 describes the change abstractly as "a definitional boundary" and "the labelling that defines the two books". Reference [1], the publisher's own Technical Notes, is cited once, in section 2.1, without a paragraph number, and its content is never used.

This is the single biggest obstacle to the paper doing what the journal's readership would want it to do. An official statistics audience reads a paper like this to learn what class of producer decision creates this failure mode, so as to recognise it in their own series. As written, the reader learns only that some undescribed change happened in 2016, dated by note rows the paper read mechanically. That is not a description in which an NSO can recognise its own practice.

It also leaves an analytical choice unjustified. The paper excises a bridge window between 2015 and 2018 rather than fitting a level shift, and section 2.3 offers no reason beyond the segmentation function. The obvious referee demand, which I would otherwise make, is: why not simply fit a level-shift regressor at the change date, as pre-adjustment practice would? The answer is available in the publisher's own Technical Notes, which document the change as phasing in over roughly a year rather than landing in one quarter. A change with a documented phase-in is one for which a point level shift is the wrong model on the producer's own account, and excising a bridge is the right one. That argument is free, it is documentary rather than computed, and it pre-empts the strongest methodological objection to the paper. Its absence is a real loss.

**What would fix it.** Name the change in the Introduction and again in section 2.1. Cite reference [1] by paragraph number, as the Technical Notes are numbered and the journal will expect it. Use the documented phase-in explicitly in section 2.3 to justify excision over a point level shift. I note the register forbids taking any date from a source other than the publisher and forbids inferring a date from a release period; the fix must therefore quote the publisher's own dated text and nothing else, and I would expect the revision to say where each date comes from.

### Major 5. The comparability-over-time literature is cited once and never engaged

The relevant literature is compressed into a single paragraph at line 30 of the Introduction and never returns. References [8] to [13] appear there and in no other section. The Discussion, which is where a methods audience expects the engagement, cites only quality frameworks and communication guidance.

The consequence is that the paper never discharges the obligation its own gap statement creates. It says "What is missing is the case in which the discontinuity cannot be estimated well enough to license any adjustment", which is the right gap. But it never says why the established remedies fail on this series. Specifically:

- Intervention analysis in a state-space model, references [11] and [12], is the standard route to a discontinuity estimate when no parallel run exists. The paper cites both and never says why the intervention effect is not identified here. The honest answer is the dispersion, and it is a two-sentence argument the paper is already equipped to make.
- A level-shift regressor in pre-adjustment, reference [26], is cited only for the choice of seasonal indicators over a seasonal adjustment filter. It should also be cited where the paper explains why absorbing the jump does not restore comparability between the two books' definitions.
- The comparability ratio from a bridge study, reference [8], is the canonical fix. The paper never says that no bridge study exists for this change, which is the reason the comparability-ratio route is unavailable. That sentence is the paper's clearest connection to established practice and it is missing.
- Section 3.3's bridge result, an interval spanning 1.00, is precisely the situation covered by the published interpretive rule that a comparability ratio whose confidence interval includes 1 shows no significant difference. The paper currently presents this as a property of its own registered rule. Citing the established practice would turn a registered threshold into conformity with what national statistical offices already do, which is exactly the move that makes an official statistics referee comfortable. I am not asking for the claim to be strengthened; the claim is what it is. I am asking for it to be placed.

**What would fix it.** Move the literature engagement out of the Introduction paragraph and into a short Discussion subsection, roughly 400 words, that takes each established remedy in turn and says why it is unavailable or insufficient here. This is the addition most likely to change a hostile referee's mind at this journal.

### Major 6. The producer recommendations are not actionable as written, and omit the standard remedy

Section 4.3 is the part of the paper a producer will read most carefully, and it is currently the weakest.

> "First, publish a dispersion statistic for each series, or the disaggregation from which a user can estimate one"

A producer cannot act on this. The paper's own dispersion estimates for the same series, on the same counts, are 280.05281 under one admissible specification, 292.76921 under the other, and 152.79 fitted over the pre-window, and section 2.5 describes an eighteen-cell grid over grain, seasonal treatment, trend form and cross-book aggregation. The paper also reports, correctly and as weakened, that the excess is materially sensitive to trend specification. A recommendation to publish "a dispersion statistic" without naming a specification asks the producer to make exactly the choice the paper has shown to be consequential and unresolved. Recommendation four, publish the interval the producer's variability implies, inherits the same problem, since the interval depends on the same choice.

Separately, the four recommendations omit the remedy this literature actually prescribes: a bridge study or parallel run at the definitional change, in which a sample of records is classified under both definitions for a period so that the discontinuity can be measured. That is the standard answer in comparability practice and the one an NSO reader will expect to see named. Its omission is conspicuous given that the paper's whole argument is that the discontinuity could not be estimated after the fact.

**What would fix it.** For recommendation one, either name the specification the producer should publish and accept that it is a convention, or reframe the recommendation as publishing the disaggregation from which any user can estimate dispersion under their own specification, which is the version the paper's own sensitivity finding supports. For the omission, add a fifth recommendation: where a definitional change is planned, dual-classify for a transitional period so that a comparability ratio can be estimated while the information still exists. That recommendation follows directly from the paper's finding and costs it nothing.

### Major 7. The screen is recommended to producers without disclosing its known error direction

Section 4.3 offers the screening statistic as a tool producers should adopt, and section 3.7 reports that it agrees with the realised outcome on both series of the demonstration set. But the object records two known disagreements on the procedure's own control construction, at screening values of 0.435209 and 0.550265, in both cases predicting failure where the realised outcome was a pass. That is a conservative error direction, which is good news for the tool, and it is a property a producer adopting it needs to be told.

A statistic recommended for routine publication whose error direction is documented in the workspace but not in the paper is an actionability defect. It is also an easy win: a screen that errs towards declaring a series unreadable is a screen a cautious producer can adopt without fear of false reassurance.

**What would fix it.** One sentence in section 2.8 or section 3.7 stating that on the constructed controls the screen's disagreements run in the direction of predicting failure against a realised pass, and that its error direction is therefore conservative.

---

## 3. Minor points

**M1. Section 2.2 defines the compression factor incorrectly for one of the two books.** The text reads: "$C_b$ is the compression of book $b$ across the two years, the factor by which its possessions per arrears case has fallen." From Table 1, the non-regulated book's possessions per arrears case is 0.093853 in 2009 and 0.114595 in 2025, so its compression factor is 0.818995 and the ratio rose rather than fell. The definition should be neutral as to direction: the factor by which possessions per arrears case has changed, with values below 1 denoting a rise. This matters slightly beyond pedantry, because the headline 5.6965 is a ratio of a fall to a rise, not a ratio of two falls, and a reader who takes the stated definition at face value will misread the arithmetic.

**M2. Section 3.3 gives two different governing bridge lower bounds in consecutive paragraphs.** Line 131 reports the governing interval as [0.6891, 5.8286]; line 133 reports "a bridge lower bound of 0.732701 under the registered dispersion and 0.670966 under the governing one". The Conclusion repeats both inside a single paragraph. A careful reader sees 0.6891 and 0.670966 both described as governing and concludes one of them is a mistake. I understand from the record that these come from different estimation windows for the whole-span dispersion and that both are certified in their own place, but the manuscript must reconcile them on the page. Either state the two windows explicitly, or separate the two results so that the word "governing" does not attach to two numbers in the same subsection.

**M3. "Both series of the demonstration set" reads as a contradiction of the paper's stated limitation.** Section 3.7 says the screen "agrees with the realised width-floor outcome on both series of the demonstration set", while section 5 and the Introduction both say "the demonstration set is one real series returning one terminal state". The two are reconcilable, because the two series are the two books of the same panel, but the paper never says so. Add "the regulated and non-regulated count series of the single demonstration panel" at first use.

**M4. The comparability pair behind the 6.49 per cent figure is not described.** Section 3.7 reports that the screen "differs by 6.49 per cent across the registered comparability pair", immediately after two real-data values, which invites the reader to take it as a real-data property. It is not: it is computed on a constructed pair differing only in aggregation grain, one natively quarterly and one aggregated from monthly, and it is the same fixed figure across the real run and both controls. Say what the pair is and what invariance it tests.

**M5. The Tukey fence in section 3.7 is vacuous on the side that matters.** The fence is reported as [-0.499184, 0.943765] for a headroom statistic that cannot be negative. No series can fall below the lower limit, so "not an outlier of that subset" carries information only on the upper side, which is not the side the paper's series sits on. Say so, or drop the fence and rely on the rank, which is already reported as weakened for an independent reason.

**M6. The stable contrast is never reported although its standard error and interval bound ratios are.** The paper reports SE(ln rho_stable) = 0.786018 and four interval bound ratios without ever giving the quantity they belong to. I understand and respect the reason: reporting it would invite the reading the paper refuses. But the reader is entitled to know what number has that standard error, and a silent omission looks like withholding rather than discipline. Either give it once with the explicit statement that it may not be read, or state in section 2.2 that it is deliberately withheld and why. The latter is probably safer and costs one sentence.

**M7. The paper is entitled to report the near-threshold detection rate and does not.** This is the one place where the prose is weaker than the evidence licenses. The certification permits the near-threshold detection rate on the true-by-construction panel to be reported as a power statement, provided it is written as a power statement and not as a verdict. Section 3.6 currently reports only the far-from-threshold result of 21 of 21. Adding the near-threshold rate, framed as a power property of the procedure, would tell a reader what the procedure's resolution actually is and would strengthen section 3.6 without any new claim. I raise it because a referee should not let a paper under-report itself.

**M8. Two inclusion criteria for the screening panel are stated and not reconciled.** Section 2.8 defines the panel as series "carrying at least twelve positive quarters", then excludes one series because it "carries fewer than two complete calendar years". These are different criteria. Say which is the inclusion rule and which is the computability rule.

**M9. There is no figure.** For a paper whose entire argument is that an interval is too wide to separate 1.50 from 2.20, a single figure showing the governing interval against those two thresholds under the four enumerated dispersion choices would do more work than any paragraph in section 3.4. The journal's thirty-page limit leaves ample room. I would also consider a second panel showing the standard error decomposed into its count component and its dispersion component, which is the paper's central point and is currently carried entirely by two numbers in prose.

**M10. Reference hygiene.** Reference [17] is given as "(n.d.)" with no date, no URL and no access date, which will not pass copy-editing. References [18], [20], [30] and [31] carry no locator. Reference [1] should be cited by paragraph number given how much of the documentary argument depends on it. Several references carry no DOI where one exists ([3], [6], [10], [22], [25], [27]); these should be completed before submission.

**M11. Section 2.4's heading undersells its own content.** "This subsection is arithmetic and not a finding" is exactly the right disclaimer and I am glad it is there. But the algebra is correct and useful, and I checked it: a width floor pass does imply that the minimum cell count is at least 25 times the product of dispersion and the square of the carrying factor. Consider stating the implication as a general property of any procedure combining a width floor with an event floor, which is a genuinely transportable observation, while keeping the disclaimer that it is structural rather than empirical.

---

## 4. Things I checked and am not objecting to

I record these so the authors do not spend revision effort defending them.

- I am not asking for an interpretive conclusion about conduct regulation. The paper is right to refuse one and right to say so as often as it does. Section 5's closing sentence is the correct posture.
- I am not asking for the second application to be restored. Section 5 states plainly that it was attempted and deleted on evidence, gives the assembled corpus, and reports the two findings that delete it in the body rather than in a supplement. That is the right handling.
- I am not asking for the undocumented break to be used. Section 2.7's mandatory statement is the most creditable paragraph in the manuscript.
- I am not asking for the weakened claims to be stated more strongly. All three are labelled weakened wherever they appear, which I verified.
- The claim that the procedure carries no series-specific branch, at zero matches across 690 executable lines with eight of eight controls passing, is properly evidenced and correctly stated.

---

## 5. Summary of what is required for acceptance

Majors 1 and 2 must be fixed because they misdescribe what two claims rest on. Major 3 must be fixed because the paper currently attributes to the publisher an assertion the publisher never made, and contradicts itself doing so. Major 4 must be fixed because without it the journal's readership cannot use the paper. Majors 5 to 7 are what raise it from a sound note to a paper an NSO would act on.

None of this requires new computation. Every number I have asked for is already in the results object. On that basis I expect one revision round to be sufficient, and I would be glad to see the paper again.
