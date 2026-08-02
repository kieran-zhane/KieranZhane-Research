# Referee report

**Manuscript:** A Published Contrast That Cannot Be Read: Dispersion Rather Than Thin Counts in an Official Arrears and Possessions Table, and a Documentation-First Restriction Procedure

**Journal:** Statistical Journal of the IAOS

**Referee background:** I work on mortgage arrears and possession outcomes and I have quoted the MLAR series in published work. I am not a specialist in generalised linear model diagnostics, and I have reviewed this as an applied reader of the return rather than as a methods referee.

**Recommendation: major revision.**

I want to be precise about what I mean by that, because it should not be read as doubt about the contribution. Nothing I ask for requires new analysis, new data collection, or any recomputation. Every fix below is prose. I am asking for major rather than minor revision for one reason only: sections 4.2 and 6 make a generalising claim that the paper's own screening panel does not support, and withdrawing a claim is not something I am willing to wave through on trust. I expect one round.

---

## 1. Does this change what I do?

Yes, but not in the way the paper seems to think, and the paper is organised the wrong way round for the use I would actually make of it.

The MLAR verdict itself does not change my practice, because I have never quoted a regulated against non-regulated compression ratio over sixteen years, and neither, as far as this manuscript establishes, has anyone else. The two citations offered in support at section 1, Buchak et al. and Aron and Muellbauer, establish that regulated against non-regulated comparisons are a live research object; neither makes this comparison on this table.

What would change my practice is the screening statistic. A quantity computable from a published quarterly count series alone, whose function signature is mechanically checked to admit no segmentation, documentation or second-book argument, and which agrees with the realised width-floor outcome on both books of the demonstration panel, is a thing I could run tomorrow before quoting any long-span ratio built from MLAR counts. That is the deliverable. It currently lives in section 2.8 and section 3.7 and enters the Discussion only in the last clause of the last sentence of section 4.3. I would promote it.

I checked the certification record before writing that, because my instinct was to ask for the screen to be claimed more strongly. It is not under-claimed on the evidence: agreement is certified on two books and two books is what it is. My complaint is about placement, not about strength.

---

## 2. Major points, ranked by how much they threaten the paper

### Major 1. The panel headline generalises a thin-counts finding as though it were a dispersion finding, and it is the sentence a policy reader will misuse

This is my most serious objection and it goes to the paper's second contribution.

Section 4.2 is headed "The condition is not peculiar to one table" and opens: "The screening primitive is reportable only as a count: 245 of 245 computed published series fail the width floor, with 222 of them unable to pass at any dispersion." Section 6 closes: "the screening count reported here suggests the condition is common rather than exceptional."

The paper's headline finding about MLAR is that the counts are ample and dispersion binds. But "unable to pass at any dispersion" means the series fails at Poisson dispersion, that is, at the most favourable value available, which is a statement that its counts alone are too thin. On the paper's own arithmetic, therefore, 222 of the 245 panel series fail for the opposite reason to MLAR, and only 23 are in MLAR's position at all. Section 4.2 presents the two as one condition. They are two conditions and the paper knows the difference well enough to have made it the subtitle.

The composition of the panel makes this worse. Section 2.8 names the sources but never says what the panel is made of. On the results object it is 214 Ministry of Justice rows, 21 Consejo General del Poder Judicial rows, 8 Central Bank of Ireland rows, 2 FCA and Bank of England rows and 1 Instituto Nacional de Estadistica row, and 210 of the 246 are at court grain, that is, individual county courts. The paper's own section 3.7 already half-discloses this without saying so: "the width floor is the sole failing floor for 146 of the 246 rows read" leaves 100 rows on which some other floor also fails, and the event floor is 25.

So the true content of the count is: in a panel of possession and foreclosure count series that is overwhelmingly made of individual county court rows, all 245 computable rows fail a width floor that was fixed to separate 1.50 from 2.20 on a different question. That is a defensible and interesting sentence. "The condition is common rather than exceptional" is not, and a policy reader will take it to mean that official statistics generally cannot be read, which is not what was shown and not what the authors believe.

**What would fix it.** (i) Retitle section 4.2 to something like "The condition is not confined to this table's two books". (ii) In section 2.8, state the panel's composition, including the court-grain share, and say plainly that it is a topic-specific assembly of possession and foreclosure series and not a sample of official statistics. (iii) In section 4.2, separate the two conditions in one sentence: on MLAR the counts are ample and dispersion binds; on 222 of the 245 panel rows the counts alone are the constraint; 23 rows are in MLAR's position. (iv) Delete "the condition is common rather than exceptional" from section 6, or replace it with a statement about this panel only. (v) Consider reporting the panel's distribution of smallest endpoint-year counts so a reader can see what kind of series these are. The figures are in your results object; if reporting them requires a register entry, say so rather than reporting them uncertified.

None of this touches the certified count. "245 of 245 computed published series fail the width floor, with 222 of them unable to pass at any dispersion" survives verbatim.

### Major 2. There is no statement of what the verdict does and does not cover, and the title invites the widest possible reading

The title says the contrast cannot be read "in an Official Arrears and Possessions Table". The abstract's closing disclaimer is "No conclusion about conduct regulation follows." That disclaims the finance reading and leaves untouched the reading a housing policy audience will actually take, which is that MLAR arrears and possessions figures cannot be relied on.

The paper never tells me which of my uses of MLAR are affected. The verdict is returned on one estimand: a log ratio of two book-level compressions, formed from eight annual cells, across a sixteen-year span containing a documented perimeter move, judged against a width floor of 0.20 chosen to separate 1.50 from 2.20. That is a narrow object. Nothing in the paper bears on the published possession counts themselves, on the arrears stock, on quarterly levels, or on any estimand that is not a long-span log contrast. As written, a reader has to infer that.

**What would fix it.** A short subsection, of the same declared character as section 2.4 ("This subsection is arithmetic and not a finding"), stating the scope of the verdict: the estimand it binds on, and that no verdict is returned here about any other quantity formed from the return. Do not convert this into a clean bill of health for anything else. The honest form is "the procedure was run on one estimand and returns a verdict about that estimand", not "other uses are fine".

I would also drop "in an Official Arrears and Possessions Table" from the title in favour of naming the estimand. The title is the string most likely to be quoted without the paper attached.

### Major 3. "MLAR sheet 1.7 asserts a contrast of 5.6965" attributes to the FCA and the Bank an assertion neither of them made

The abstract opens: "A published FCA and Bank of England table, MLAR sheet 1.7, asserts a regulated against non-regulated compression contrast of 5.6965 on possessions per arrears case over 2009 to 2025."

The table asserts no such thing. It publishes counts. The contrast is a quantity the authors formed from those counts, and the manuscript says so correctly twice: at section 1, "A reader who sets one book's change in possessions per arrears case against the other's over 2009 to 2025 obtains a compression contrast of 5.6965", and at section 3.1, "The contrast is the quantity a reader of the table would form". Those two formulations are honest. The abstract's is not, and the same verb recurs at section 3.1's opening sentence.

For a policy audience the difference is material. "The FCA asserts X and X cannot be read" is a much more damaging statement about a producer than "a reader who forms X from the FCA's published rows cannot read it", and only the second is true.

I recognise that the value 5.6965 is certified and I am not asking for it to move. My objection is to the verb, which is not part of what the certification establishes.

**What would fix it.** Replace "asserts" with "is implied by" or "a reader of the table obtains", in the abstract and at section 3.1, and align the introduction. If the exact sentence is mandated by your certification record, add the clarifying clause immediately after it in the abstract.

Related, and worth a sentence somewhere: is this comparison one anyone has actually made in print, or one the table makes available? If the former, cite it. If the latter, say so. It changes the reader's sense of what is being corrected, and the honest answer appears to be the latter.

### Major 4. The documentation-first rule appears to license excluding the terminal year 2025, and the paper does not explain why it does not

Section 3.3 states that "a second documented reporting change sits inside the terminal endpoint year of that comparison, at 2025Q2". Section 2.3 states that the procedure excludes endpoint years 2016, 2017, 2020 and 2021, and retains 2025 as the terminal year. Both books at 2025 are among the eight adjudicating cells.

A reader is entitled to ask why a documented reporting change inside an endpoint year excludes 2016 and 2017 but not 2025. Presumably the register classifies window-moving changes separately from other dated changes, and section 2.1 hints at this in describing `EW_CHRONOLOGY` as carrying "the window moving changes, the integrity candidates, the excluded endpoint years". But the classification rule is never stated, and this is the one place where the claim that windows are "fixed by the publisher's own dated changes and by nothing else" visibly has a gap that a reader cannot close.

**What would fix it.** State the register's classification rule that distinguishes a window-moving change from a dated change that does not move the window, and state that the classification was fixed in advance. I am not asking you to rerun the procedure with 2025 excluded, and I am not asking you to speculate about what that would return.

### Major 5. The paper never says what the documented 2016 change actually was

Throughout, the change is referred to only by its effect: "the documented change", "a definitional move", "the first documented window moving change at 2016Q1, the last at 2016Q3", "the labelling that defines the two books". Nowhere does the manuscript tell a reader what moved, or why.

This is available in the paper's own primary citation, reference [1], the MLAR Technical Notes, and it matters for three reasons. First, a housing policy reader cannot evaluate a definitional diagnosis without knowing the definition. Second, the phase-in is documented by the producer as gradual rather than instantaneous, which is precisely why excising a bridge window is the right treatment and fitting a point level shift is not. As written, the obvious objection, "why not just fit a level-shift dummy", is answered only obliquely at section 2.7 in terms of the undocumented break scan, and never on the producer's own account of the move. Third, the Technical Notes also document that possessions are counted on loan accounts rather than borrowers and that second charge possessions are reported asymmetrically, which is a producer-stated reason the numerator and denominator do not cover the same population, biting on exactly the loans that crossed the perimeter.

**What would fix it.** One paragraph in section 2.1 setting out the documented moves, cited by Technical Notes paragraph number, and one sentence in section 2.3 saying the phase-in is documented as gradual and that this is why a bridge is excised rather than a shift fitted. This is quotation of a cited public document, not a new empirical claim, and it touches no certified figure. Keep it strictly to the FCA's own published notes; do not import dates from elsewhere.

This is the single change that would most raise the paper's standing with a housing policy readership.

### Major 6. The possession moratorium is never named, and it is the first thing a reader in this field will suspect

Any arrears reader seeing a dispersion of 280 on a quarterly possessions series spanning 2018 to 2025 will immediately think of the possession moratorium and the subsequent resumption, which took new possessions to near zero and then back. The paper anticipates the objection at section 3.5 and answers it correctly and in weakened form: "Fitted over the pre-window alone it stands at 152.79, against the same allowance of 18.13, but the excess is materially sensitive to trend specification and this is reported as weakened."

That is the right answer, appropriately hedged, and I am not asking for it to be strengthened. My objection is that the mechanism is never named, so the reader does not know that the sentence is answering the question they are asking. Two or three sentences in section 3.5 naming the moratorium as the mechanism a reader will suspect, and then giving the pre-window figure in its weakened form, would do it. No new number.

### Major 7. Internal contradiction on the size of the demonstration set

Section 3.7: "agrees with the realised width-floor outcome on both series of the demonstration set". Sections 1 and 5: "the demonstration set is one real series returning one terminal state".

Read side by side these contradict each other, and a reader who notices will not know which to believe. I take it that the first refers to the two books of the MLAR panel and the second to the panel as a whole returning one terminal state. That is not recoverable from the text.

**What would fix it.** In section 3.7 write "on both books of the demonstration panel". Keep the limitation sentence exactly as it stands.

---

## 3. Minor points

1. Section 4.3, recommendation four: "do not print a headline contrast alone: publish beside it the interval that the producer's own variability implies". The producer does not print this headline contrast; the paper formed it. Either restate as a recommendation about published levels, which is a different and larger ask, or drop it.

2. Section 4.3, opening: "Four changes would repair this at the source, each cheap relative to the collection already done." Cheapness is asserted, not evidenced, and recommendation three is a real reprocessing exercise. "None of the four requires new collection" is true and defensible; use that.

3. Section 3.7: "ranking 6 of 13". The direction is not stated, so the reader cannot tell whether sixth is good or bad. It is sixth from the bottom on headroom. Say so.

4. Section 3.7: the Tukey fence is quoted as "[-0.499184, 0.943765]". Headroom is non-negative, so the lower limb cannot exclude anything and "not an outlier" has content only on the upper side. One clause noting this.

5. Section 3.7: the mandatory companion sentence, that the denominator floor was evaluable on only 3 rows, is present but sits in a separate sentence after the binding-constraint claim. Put it in the same sentence. A claim about which of two floors binds, where one was evaluable on three rows, should carry that qualification in the same breath.

6. Sections 1, 2.9 and 3.6 report "zero matches across 690 executable lines" without ever saying what was searched for. "Zero matches" is uninterpretable without the token classes. Name them in section 2.9.

7. Section 3.6, closing: "Registration alone is no protection here, since a positive control can be registered with the confound running in the wrong direction and still pass, at a measured crossing of 1.000000." I cannot tell what the crossing measures. One clause of explanation, or move it.

8. Section 2.8 gives the panel inclusion criterion as "at least twelve positive quarters", but section 3.7 excludes the Mayors and City of London Court row for carrying "fewer than two complete calendar years". These are different criteria and both appear to be operative. State both in section 2.8.

9. Table 1: add a note that the arrears column is the mean of four quarter-end stock values, so a reader does not conclude that the FCA publishes fractional arrears cases. It is stated in section 2.1 but the table travels separately.

10. Sections 1 and 3.3: "at least nine dated reporting instructions, of which two land on sheet 1.7 or inside an endpoint year ... and a second documented reporting change sits inside the terminal endpoint year". Having just said "two", "a second" reads as a third thing. Rephrase.

11. Reference [17], Office for Statistics Regulation, is cited "(n.d.)" with no date and no locator. In a paper submitted to an official statistics journal about documentation discipline, an undated citation of a regulator's systemic review is a poor look. Supply the date and locator or drop it.

12. Reference [20], the ECB manual, is the paper's one concrete precedent for the proposed fix and is cited without a chapter or section locator. Give the reclassification-adjustment section.

13. Reference [1] is the paper's primary methodological source and is cited bare. Cite it by paragraph number, which ties to Major 5.

14. Consider adding the claimant count and Universal Credit case as a precedent in section 4.3. It is the closest UK instance of a producer actually acting on a perimeter change that made a headline series misleading, and the paper's recommendations are addressed to a producer.

---

## 4. The interpretive paper this is not

I should say plainly that I came to this manuscript wanting a different paper. What I want to know is whether lending inside the conduct perimeter converts arrears into possession differently from lending outside it, and this paper tells me that MLAR sheet 1.7 cannot answer that question. I accept the finding. Four certification rounds is more discipline than most submissions in this field carry, and I am not going to ask the authors to claim what they have established they cannot claim. Section 5's closing sentence, "no claim is made here about mortgage conduct regulation in any jurisdiction", is the correct sentence and it should stay.

The absence does bother me, and I think it can be addressed honestly at no evidential cost. What the paper does not do, and could, is tell me where an answer would have to come from. A short paragraph in section 4.3 or section 5 saying what a series would need to carry in order to support this comparison, drawing on what the paper has already established (a producer-dated definitional chronology, a published dispersion or the disaggregation to estimate one, segment figures either side of a documented move, and a numerator and denominator covering the same population) would convert the paper from "this cannot be done here" into "here is what would make it possible". That is a research-agenda paragraph, not a claim, and it is the thing that would make me cite this paper rather than merely note it.

---

## 5. Presentation and journal fit

The paper is in scope for this journal and is the kind of submission it exists to publish. The abstract is at 199 words against the 200-word limit, which leaves no room for the six-word scope fix I ask for at Major 1; something else will have to give. Five keywords, within the four to five range. The body is around 6,150 words with 32 references, comfortably inside the 30-page cap.

Two presentation notes. The abstract places the 245 count immediately after the transportability claim, which is the juxtaposition most likely to produce the misreading described at Major 1; six words naming the panel as possession and foreclosure series would defuse it. And the reference list is not consistently locatable: several entries carry DOIs and several closely comparable ones do not.

---

## 6. Summary

The core of the paper is sound and unusually well disciplined. The diagnosis holds, the arithmetic reproduces, the refusal to over-read the null is exemplary, and the honest reporting of two negative results in the main text rather than a supplement is to the authors' credit and should not be edited out. The screening primitive is the transportable contribution and deserves more prominence than it has.

What I am asking for is that the paper stop one step short of where it currently stops: withdraw the generalisation from a possession and foreclosure panel to official statistics at large, tell the reader what the verdict does and does not cover, stop attributing the contrast to the producer, and tell a housing reader what the 2016 change actually was. All of that is prose. None of it requires a single number to move.
