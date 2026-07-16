# Round 2 — Referee 3 (editor's eye) — Ecological Economics

**Manuscript:** "Retrofitting the Metric: Energy-Efficiency Subsidies and the Reflexivity of England's Fuel-Poverty Indicator" (~10,455 words body; revised submission)

**Reviewer position:** I did not see the first version. I judge the paper as it stands, with an editor's questions: does it survive desk screening, and will anyone cite it? I have read the manuscript, the figures, the visual abstract, and the response memorandum, and I independently checked the gap claim against the literature.

---

## 0. Verdict up front

**Desk reject: NO.** Send it to review. But the margin is thinner than the authors think, and the things that make it thin are all fixable in text, which is why my recommendation is revision rather than rejection.

**Can a paper whose central finding is that its own headline died get published in this journal?** Yes — but only because this is not actually that paper, and the authors need to stop half-writing it as if it were. The publishable object here is an indicator-critique paper with two transferable quantitative recipes and a demonstrated mechanism, sitting squarely in this journal's oldest tradition (the ecological-footprint critiques, the Beyond-GDP literature: papers whose entire contribution is "this metric cannot support the sentences built on it" — Fiala's footprint critique is one of the most-cited papers this journal has published). The dead headline is the *demonstration*, not the finding. Where the manuscript understands this, it is good. Where it forgets — and it forgets in about six specific places itemised below — it reads like a corrected programme evaluation wearing a concept as a disguise, and that is the version that gets desk-rejected and, if published, ignored.

**Recommendation: moderate revision.** No new analysis is required. Every required change is textual: positioning (one genuine hole — see MAJOR 1), one internal-consistency breach the authors created with their own evidential rule (MAJOR 2), removal of revision scar tissue (MAJOR 3), foregrounding of the general result (MAJOR 4), cuts (MAJOR 5), and abstract/title surgery (MAJOR 6).

---

## 1. Desk-screening analysis: what would bounce this, and why it (barely) doesn't

Editors bounce papers that pattern-match to "we ran an evaluation and it didn't work." This manuscript triggers that pattern in four concrete places:

1. **The title** ends on "England's Fuel-Poverty Indicator" — a national case study of a national statistic. Nothing before the colon signals that §7.3 exists.
2. **The abstract's midsection** is a wall of coefficients (−0.52, −0.06, −1.76, +0.18, p = 0.314, 0.87–3.88, 245%) that reads like a robustness appendix, not a contribution. An editor skimming to word 150 meets the corpse of the estimate before meeting the reason to care.
3. **§7.1 opens**: "The paper set out to evaluate a retrofit subsidy using the state's own poverty statistics and discovered that those statistics cannot perform the task." That sentence is honest and I would keep a version of it — but it is also the single most desk-reject-shaped sentence in the manuscript, and it is load-bearing for the "salvage operation" reading.
4. **The revision scars.** Four times the text says a claim "is withdrawn" (§6.3 twice, §6.5, §6.6). Withdrawn from *what*? A fresh reader has never seen the claims being withdrawn. This voice only makes sense against the prior version, and it broadcasts "this paper used to say something else." Figure 4's x-axis label literally says "(published headline)" — nothing was ever published. These are leaks of internal history into a document that must stand alone.

What saves it from the bounce: §1's first paragraph is genuinely general and genuinely good; the three-fold contribution statement is explicit; §7.3 does the generalisation work with named EU instruments rather than a gesture; the data construction (edition-differenced ECO flows, externally anchored to the published England totals) is a real asset independent of any estimate; and the reproducibility apparatus is exemplary. A competent editor will see past the pattern-match. A rushed one might not. The revisions below are about not requiring the editor to be competent.

**Is the reframing a genuine contribution or a salvage operation?** Both, and the paper should own it. The salvage is disclosed (the response memo is a model of the genre), and the salvaged object is more useful than the original: a −1.76 pp "ECO cut fuel poverty" result would have been one more uninterpretable UK programme estimate; the demonstration that the estimate is (a) unrecoverable from targeting and (b) inside the pure-reclassification band is a result other people can *use*. The test for salvage-vs-contribution is whether the negative result generalises beyond the case, and §5.1 + §6.4 + §7.3 pass that test. What fails it is the residual evaluation-paper skeleton (see MAJOR 5): 3,000 words of §6.3 forensics exist to autopsy a design the paper no longer believes, at a level of detail only the original headline would justify.

---

## 2. Is the null-result framing publishable at this journal?

Yes, with a caveat the authors should take seriously: **this journal publishes measurement critique when the critique is structural, not circumstantial.** "Our estimate was confounded" is circumstantial — a fact about one design meeting one dataset. "This class of indicator cannot register the thing it is used to certify, and here is the arithmetic" is structural. The manuscript contains both, and its citability depends entirely on which one leads.

The structural results, in order of generality:

1. **The reclassification band (§6.4).** An accounting bound computed from published inputs, showing the conventional estimate is inside the range pure definitional exits would produce. This is a *recipe* — any efficiency-conditioned indicator anywhere can be subjected to it. Most citable thing in the paper.
2. **The dilution arithmetic (§5.4/§6.5).** MDE ÷ treated share = required effect among the treated; 245% of baseline. Also a recipe. Referees and evaluators will reuse it.
3. **The allocation result (§5.1/§6.2).** The published LA rate is a model prediction from static attributes constrained to regional totals, so a within-authority regression recovers the official model's allocation rule, not local treatment. This is the deepest result in the paper and it is currently the least foregrounded (MAJOR 4) — it applies to *every* model-based small-area statistic used as an evaluation outcome, far beyond energy.
4. The failure of TWFE + battery on this application. Least general — but the twice-told demonstration (cross-section factor of nine; panel sign reversal) is pedagogically strong.

The intellectual honesty is, as the authors evidently know, not the contribution. Honesty gets you trusted; it does not get you cited. Items 1–3 get you cited.

---

## 3. The concept: does "metric-embedded treatment" earn its keep?

**Verdict: keep it, conditionally.** It names a real configuration that existing terms do not quite cover: Goodhart/Campbell require optimising agents and strategic corruption of the measure; "measurement reactivity" is about the act of measuring changing behaviour. This configuration needs neither — the paper's own line, that the reflexivity arrives "through honest arithmetic rather than through gaming: nobody need manipulate anything for the measure to stop measuring" (§1), is the best sentence in the manuscript and is precisely the distinction that justifies a new term.

Three conditions:

1. **Formalise it once.** §1 defines it in prose ("the policy instrument acts directly on a constitutive term of the measure used to score it"). Give it two numbered conditions and a corollary — (i) indicator I conditions deprivation status on attribute A; (ii) instrument T is funded to change A; corollary: ∂I/∂T ≠ 0 by construction, so I is uninformative about welfare effects of T. Five lines, ideally displayed. A concept that is only ever prose gets paraphrased; a concept with conditions gets cited by name.
2. **Do the due diligence against development economics.** Multidimensional poverty indices (Alkire–Foster family) have exactly this structure when governments target the deprivation indicators directly — a housing programme that installs floors or water connections mechanically reduces the MPI. If that literature has already named this (I do not believe it has, but the authors must check — CONEVAL's measure and Mexico's programme targeting is the obvious place), the coinage collapses and the paper must say "known in the MPI literature as X; we quantify it for energy poverty." If it has not, §7.3 gains a sentence: the configuration extends beyond energy to any counting-based multidimensional measure targeted on its own components. Either outcome strengthens the paper; not checking risks a round-3 referee doing it for you.
3. **Do not let the concept take credit for the battery.** The concept (definitional reclassification) is established by §6.4's arithmetic and operates at the household definition and the national totals. The battery result (§6.2) is a *different* mechanism — allocation-model confounding plus targeting — which §5.1 is admirably clear about but the abstract blurs ("Naive evaluation recovers that targeting… the metric cannot distinguish reclassification from relief" reads as one phenomenon; it is two). One sentence in §7.1 stating the two-mechanism structure plainly: the indicator fails twice, definitionally at construction and observationally at publication.

Would I require it removed? No. Would I require conditions 1–3? Yes.

---

## 4. Title

"Retrofitting the Metric" is good — memorable, truthful, and the pun does real work. The subtitle undersells the paper twice: "Reflexivity" is the wrong register (it signals an STS essay or a Soros homage, not a quantified demonstration), and "England's Fuel-Poverty Indicator" declares a case study. Against that: "fuel-poverty" in the title is worth keeping for search discovery.

Options, in my order of preference:

1. *Retrofitting the Metric: Why an Efficiency-Conditioned Fuel-Poverty Indicator Cannot Validate the Subsidy It Scores* — states the general claim, keeps the search term, keeps England implicit until the abstract. (The visual abstract's own title — "England's fuel-poverty indicator cannot validate the subsidy it scores" — is better than the manuscript's title; the authors already wrote the fix.)
2. *Retrofitting the Metric: Metric-Embedded Treatment in England's Fuel-Poverty Indicator* — if the concept is to be the citable object, put it in the title; this is how coined terms propagate.
3. Current title — acceptable, third-best. If retained, at minimum swap "Reflexivity of" for something with a verb's energy.

---

## 5. Abstract (248 words)

The first sentence is the right sentence and should not be touched. Sentence two (naming the concept) earns its place. The problem starts at "Delivery is strongly targeted": from there to "contains it" the abstract is nine numbers deep and an editor's eyes glaze. The 245% line recovers it; the last sentence (EU generalisation) is correct and well-placed.

Required: cut the coefficient recital to at most four numbers. My suggestion for the midsection: targeting (r = 0.70), then *one* sentence for the collapse ("a conventional within-authority estimate of −1.76 pp per 100 measures per 1,000 households reverses to a null under controls demanded by the indicator's own construction"), then the band (0.87–3.88 pp contains it), then 245%. Drop −0.52/−0.06, drop +0.175/p = 0.314 (the exact reversed coefficient belongs in §6.2, not the abstract), drop "3.5-fold" (r = 0.70 carries the targeting point alone).

Also required: "statistically indistinguishable from pure definitional reclassification" — the band is an accounting range under a sensitivity grid, not a statistical test. Say "cannot be distinguished from" or "lies within the range pure reclassification would produce." A methods referee will flag "statistically" as claiming a test that was never run. Same phrase appears in §6.4's heading logic and the Highlights; fix everywhere.

Check the journal's current abstract cap; if the guide's word limit is below 248 (Elsevier energy journals commonly cap at 150–200), the cut is forced anyway. Aim for ~180.

---

## 6. Length: ~10,455 words body

Too long for what it now is, and the excess is all in one place: the corpse-forensics. Typical full-length articles in this journal run 8,000–9,500 words all-in; this manuscript is ~10,500 *before* references and a substantial appendix. Cut 1,500–2,000 words:

- **§6.3 (the corroborating design does not corroborate): halve it.** This section is 1,200+ words and three tables autopsying a design the paper has already told us to distrust. The two punchlines worth keeping in text: the threshold range (−0.62 to −1.26, "the range is the result") and the 72.4% variance-weight result (Table 6), which is genuinely novel and quotable. Tables 5 and 7 and the implied-dose walkthrough go to the appendix; the pre-trend power discussion compresses to three sentences. The current level of detail is what you publish when the design *is* the paper.
- **§5.5 (rejected instrument): compress to one short paragraph** pointing at Table A2. The design lesson ("eligibility-rule changes re-target by construction") survives in two sentences.
- **§2.2: trim by a third.** The rebound/energy-savings review (Fowlie through Adan & Fuerst) supports no claim the paper still makes; four sentences suffice to establish that the literature measures energy, not classification.
- **§3 and §5.1 duplicate** the small-area-model description almost verbatim ("static attributes… constrained to regional totals… re-estimated annually" appears in both). State it fully once, in §5.1, and let §3 point forward.

Do not cut: §5.1, §6.4, §6.5's dilution arithmetic, §6.6, §7.3. These are the paper.

---

## 7. Citability: what gets this cited vs ignored

The demonstration — naive evaluation recovers targeting, twice, with a full battery — is the hook for *readers*, but it is not what gets *cited*; nobody cites "someone else's estimate died." What gets cited:

1. **The concept, if it is formalised and titled** (§3 above and MAJOR 6). Coined terms propagate through titles, keywords, and displayed definitions, not through prose paragraphs.
2. **The two recipes** (reclassification band; MDE dilution) — cited by anyone evaluating any efficiency-conditioned scheme, and by referees demanding the same computations from others.
3. **The allocation warning** — "do not use model-based small-area statistics as outcomes in policy evaluation; you will recover the allocation model" — cited far outside energy *if* it is stated as a portable lesson (MAJOR 4). Right now it is buried inside §5.1's LILEE-specific prose and never gets a general sentence. This is the paper's largest unclaimed asset.
4. **§7.3** — every EPBD-implementation and EU energy-poverty-measurement paper for the next five years needs a citation for "band-conditioned poverty metrics are reflexive to retrofit policy," and this paper can be that citation.

What gets it ignored: a title and abstract that say "England," "ECO," and "our estimate didn't survive." The UK fuel-poverty measurement literature will cite it either way (it is a small, attentive field); the general audience only arrives if the general claims are on the surface.

The visual abstract, for what it is worth, is the best-framed object in the submission: three panels, general title, correct emphasis. The manuscript should converge on it, not the reverse.

---

## 8. Positioning: I checked the gap claim. There is a hole.

The manuscript's positioning rests on two claims: that Middlemiss (2017) is "the closest academic antecedent of our argument" (§2.1), and that the evaluation literature "rarely evaluates the official poverty classification as the outcome," with "to our knowledge none estimates a local-authority dose-response" (§2.2). I checked. The first claim is **false as written**; the second survives, but narrowly and only because of its hedge.

- **Semple, T., et al. (2024), "An empirical critique of the low income low energy efficiency approach to measuring fuel poverty," *Energy Policy* 186** — an empirical critique of LILEE *itself*, including precisely the observation that Band-C-or-better households are excluded from fuel poverty by definition "regardless of income," with quantification of the resulting undercount against survey-measured energy insecurity. This is now the closest academic antecedent, it is in the paper's home literature, and it is uncited. A field referee will know it. The manuscript's contribution survives contact — Semple et al. critique the *static misclassification* (efficient-but-poor households invisible), whereas this paper quantifies the *dynamic reflexivity* (the instrument moves the indicator by construction, and evaluation on the indicator is thereby disabled) — but the distinction must be drawn by the authors, in §2.1, explicitly. The same group has a newer working paper proposing a replacement metric (Semple et al., "Redefining Fuel Poverty," SSRN), which confirms the field is converging on this territory: the window for owning the reflexivity point is open but closing.
- **Bridgen, P., Robinson, C. (2023), "A decade of fuel poverty in England: a spatio-temporal analysis of needs-based targeting of domestic energy efficiency obligations," *Energy Research & Social Science* 105** — LA-level, decade-long, links ECO delivery to the government's small-area fuel-poverty estimates, and concludes ECO targeting was *disappointing*: authorities with entrenched energy deprivation received relatively less support. Uncited — and it collides head-on with this paper's "one robust positive finding" ("Targeting is real," r = 0.70, §6.1). The two are reconcilable: Bridgen & Robinson target-test against *temporal persistence* of fuel poverty over 2010–2019 (largely the pre-LILEE, pre-ECO4 era), while this paper measures cross-sectional intensity against IMD levels through 2025 after ECO4's D–G/benefits rules tightened. But the reconciliation is the authors' job, not the reader's, and §6.1 currently reads as if no prior LA-level ECO-targeting analysis exists. The §2.2 sentence "to our knowledge none estimates a local-authority dose-response" survives (they cluster trajectories; they do not estimate dose-response), but the neighbouring claim that the classification-as-outcome is unexamined territory does not survive unqualified.
- Also check and probably cite: the 2025 *ERSS* critical review of English fuel-poverty definitions ("Problematisation, obfuscation and compatibility with a just energy transition"), and Rosenow, Platt & Flanagan (2013), *Energy Policy*, the standard critical assessment of the supplier obligation's fuel-poverty impact — odd to cite Rosenow (2012) and Rosenow & Eyre (2016) but not the one Rosenow paper about exactly this instrument-vs-fuel-poverty question.

To be clear about the stakes: none of these papers does what this paper does. The quantified reflexivity demonstration, the band, the dilution arithmetic, and the allocation result are all novel as far as I can determine. But the manuscript currently claims a cleaner gap than exists, in a field small enough that every plausible referee has read the uncited papers. Fix it before a referee fixes it for you.

---

## 9. Presentation

- **Figures.** Figure 1: good. Figure 2: fitted lines extend far beyond the data support in both panels (panel (b)'s line runs to residual +150 against data ending ~+55); the response memo admits this is unfixed. Fix it — it is a two-line change and referees notice extrapolated fit lines in a paper about overclaiming. Figure 3: dead axis space at 2025 (also admitted, also unfixed). Figure 4: strong figure, but the x-axis label "(published headline)" must become "(conventional estimate)" to match the caption and to stop leaking revision history. **Figure numbering is out of citation order**: the text cites Figure 4 (§6.2) before Figure 3 (§6.3); Elsevier requires citation-order numbering — renumber.
- **Visual abstract.** Rebuilt version is excellent — the strongest single object in the package. The runtime assertions against the pipeline JSONs are a nice touch nobody will see; the three-panel narrative everyone will.
- **Highlights.** Content fine, concept-first ordering correct. Check Elsevier's 85-character cap — bullets 2–4 sit at the limit. "3.5x" (Highlights) vs "3.5-fold" (abstract): harmonise.
- **Structure.** Sound. §5.1 before the specifications is the right architecture and other papers should copy it.
- **Hygiene.** "Visual abstract: `manuscript/visual_abstract.png`" is a repo path in the manuscript body — remove. "red-team computations" (Data & code availability) is internal jargon — "robustness audit" or similar. "an independent referee subsequently re-ran the analysis" — referee reports are confidential and this sentence will read strangely at any journal; say "independently re-executed" without attributing to a referee. "is documented Python in `code/`" — grammar. Reference [52] bundles two sources in one entry — split. [43] has no year. Seven keywords — check the journal's cap (typically six); if one must go, drop "measurement reactivity" (the paper argues it is *not* reactivity). JEL codes are not standard for this journal — harmless, but check the guide.

---

## MAJOR points (required for acceptance)

**MAJOR 1 — Close the positioning hole (§2.1, §2.2, §6.1).** Cite and distinguish Semple et al. (2024, *Energy Policy*) — the sentence "Middlemiss's critique … is the closest academic antecedent of our argument" is false as written and must be revised to position the reflexivity contribution against the misclassification critique. Cite Bridgen & Robinson (2023, *ERSS*) and reconcile §6.1's "targeting is real" with their "targeting was disappointing" (different targeting criteria, different eras — say so). Check the 2025 *ERSS* definitions review and Rosenow, Platt & Flanagan (2013). Full detail in §8 above.

**MAJOR 2 — The paper violates its own evidential-symmetry rule in Table A5.** The rule, stated in §6.5 and A5's note: "no result in this paper is held to a lower evidential bar than the one that killed its headline." But Table A5's full-battery column contains three coefficients that *survive* the battery — accelerated s.21 claims +0.344 (p < 0.001), pooled landlord +0.419 (p = 0.018), mortgage +0.064 (p = 0.027) — and the text dismisses the whole table as "fragile," a label that accurately describes only the arrears margin (−0.223 → +0.076, p = 0.566). Battery-surviving positive associations between retrofit intensity and possession claims are not "fragile"; they are unexplained. Worse for the authors: the §5.1 allocation argument that de-fanged the fuel-poverty battery does *not* apply here — possession claims are real administrative counts, not model-based allocations — so the paper's own logic cannot wave these away as measurement artefacts. Required: either (a) interpret them (differential post-2022 cost-of-living/eviction dynamics in high-delivery areas; the renoviction reading of the s.21 coefficient at least deserves a sentence, since Section 21 proceedings and retrofit activity have a documented relationship in the private rented sector), with the same MDE honesty applied to positives as to nulls; or (b) state explicitly why the battery, which the paper trusts when it kills a result, is not to be trusted when it resurrects one — and note that this asymmetry is uncomfortable. Silence is the one option not available: a referee who reads Table A5 (I did) will conclude the symmetry rule is applied only when convenient, and that suspicion is fatal for a paper whose entire authority is evidential hygiene.

**MAJOR 3 — Strip the revision scar tissue.** Remove or recast every construction that only parses against the prior version: the four "is withdrawn" sentences (§6.3 ×2, §6.5, §6.6 — replace with declarative statements: "These pre-trends are not clean"; "The two designs do not agree"); Figure 4's "(published headline)" axis label; "red-team computations"; the referee-re-ran sentence; the visual-abstract path line. A fresh reader must never be able to tell this paper once claimed −1.76 pp worked. Currently they can, repeatedly, and it is what makes the salvage reading available.

**MAJOR 4 — State the allocation result as a portable warning, once, prominently.** §5.1's finding — a within-area regression on a model-based small-area statistic recovers the allocation model, not local change — generalises to every modelled sub-national series used as an evaluation outcome (small-area income, unemployment, deprivation estimates across many statistical systems). The paper never says this in general form. Add one paragraph (end of §7.1 or a short §7.2 insertion) and consider one Highlights bullet. Relatedly, separate the two mechanisms cleanly where they are currently blurred (abstract, §7.1): definitional reclassification operates at the household definition and national totals; allocation confounding operates at publication. The indicator fails twice; say so in one sentence.

**MAJOR 5 — Cut 1,500–2,000 words.** Halve §6.3 (keep the threshold range and the 72.4% variance-weight result in text; Tables 5 and 7 and the implied-dose walkthrough to the appendix). Compress §5.5 to one paragraph. Trim §2.2's energy-savings review by a third. De-duplicate the small-area-model description between §3 and §5.1. Target ≤ 9,000 words body. Detail in §6 above.

**MAJOR 6 — Abstract and title surgery.** Abstract: keep sentences 1–2; cut the coefficient recital to ≤ 4 numbers; fix "statistically indistinguishable" (here, Highlights, and §6.4 — the band is accounting, not a test); target ~180 words. Title: state the general claim before the case; two concrete options in §4 above (the visual abstract's own title is already better than the manuscript's). Put either the general mechanism or the coined term in the title — one of the two must be discoverable from the title alone.

---

## MINOR points

1. **Pre-empt the over-control objection (§6.2).** A skeptical reader's first response to the battery: baseline-FP×year controls could absorb a true treatment effect when treatment is allocated on baseline FP ("bad control"). The paper's answer exists (§5.1: no direct local channel exists, so there is nothing to over-control) but is never deployed against the objection by name. One paragraph. And since everything rests on §5.1's reading of the methodology document [54], quote the six-predictor list verbatim in an appendix note so the single point of failure is verifiable without a download.
2. "statistically indistinguishable from pure definitional reclassification" — covered in MAJOR 6; also appears in §6.4 body and Highlights bullet 4's framing.
3. Figure 2: fitted-line overrun both panels; fix before submission (admitted outstanding in the response memo — "outstanding" is not a state in which to submit).
4. Figure 3: dead 2025 axis space (same status).
5. Figure numbering out of citation order (Fig 4 cited before Fig 3); renumber.
6. Highlights: verify 85-character cap; harmonise "3.5x"/"3.5-fold".
7. Keywords: seven listed; check cap (usually six). Drop "measurement reactivity" — the paper's own argument is that this is *not* reactivity.
8. Reference [52] bundles an SI and an Ofgem page in one entry — split. [43] undated. [62]'s DOI-offset explanation is good diligence but belongs in a footnote, not the reference list.
9. §6.6: "The levy falls on all bill-payers" — GB bill-payers, including Scottish and Welsh households who cannot appear in the England-only outcome; one clause.
10. Tone: "with arithmetic rather than a shrug" (§1), "we decline to report it as one" (§6.5), "stated rather than concealed" (§6.5). One of these flourishes is voice; three is performance. Keep one.
11. Data & code availability: "is documented Python in `code/`" — grammar; and mint the archival DOI before submission rather than promising it.
12. JEL codes: not standard for this journal; check the guide and drop if unused.

---

## Recommendation

**Moderate revision.** Desk reject: **no** — send to review. The concept survives scrutiny (conditional on the MPI due-diligence check), the null-result framing is publishable at this journal because the paper's real genre is indicator critique with transferable methods, and the data and reproducibility work are of archival quality. The two things standing between this manuscript and a paper that gets cited rather than merely admired are (i) a positioning hole a field referee will find in one search (MAJOR 1), and (ii) the residual habit of writing like a corrected evaluation instead of the measurement paper it became (MAJORs 2–6). All fixable in text; none optional.

**Counts: 6 MAJOR, 12 MINOR.**
