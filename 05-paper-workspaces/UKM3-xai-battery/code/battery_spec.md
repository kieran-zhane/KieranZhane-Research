# UK-M3 battery specification — tests mapped to supervisory text

This file maps **each pre-specified test in `battery.py`** to the specific
supervisory expectation it operationalises. It is the artefact that makes M3 a
*regulator-aligned* battery rather than a generic XAI-metrics dump, and it is the
honest-positioning core of the paper (per
`_shared-credit-data/docs/NOVELTY-GATE.md`: the individual axes and a US-anchored
credit-XAI framework already exist; M3's wedge is **the combination as one
battery mapped explicitly to EU supervisory text, with
recourse-robustness-under-retraining as the wedge axis**).

---

## READ THIS FIRST — sourcing discipline (no invented regulatory text)

Only two supervisory documents are cited, and only the facts **confirmed in the
novelty gate** are used. No regulatory sentence is invented, and no fabricated
text is placed in quotation marks anywhere in this repo.

| Ref | Document | Date | What is CONFIRMED (novelty gate) | URL |
|---|---|---|---|---|
| **EBA/REP/2023/28** | EBA *Follow-up report on machine learning for IRB models* | 4 Aug 2023 | Names **explainability as a *main* challenge**; gives **principle-based recommendations**; contains **NO quantitative explanation-evaluation protocol**. | https://www.eba.europa.eu/sites/default/files/document_library/Publications/Reports/2023/1061483/Follow-up%20report%20on%20machine%20learning%20for%20IRB%20models.pdf |
| **ECB IMG (July 2025)** | ECB *Guide to internal models* | July 2025 revision (supersedes Feb 2024) | ML section (Ch. "Overarching principles", §9) requires ML risk estimates to be **"plausible and intuitive"** (para 62), supported by explainability whose output must be **"robust, accurate and actionable"** (para 64), inside a **model-life-cycle / validation** framing (footnote 12; §9.3); **principle-level, not a test battery**. | https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.supervisory_guide202507.en.pdf |

The mapping below is written against these **confirmed characterisations**. The
gap M3 exploits is real *precisely because* both texts are principle-level: they
state the expectation (explainability, stability, consistency with the
model-life-cycle) but publish **no operational test**. M3 supplies the missing
tests.

> **G3 reference-verification pass — DONE 2026-07-18.** The verbatim,
> paragraph-anchored clause under each test has been pinned from the two source PDFs by
> a dedicated reference-verification pass (PDFs fetched from the URLs above and
> parsed with PyMuPDF; page numbers are the PDF-viewer pages). The former
> `[verbatim clause — PENDING PDF PIN]` slots are now filled with short (<= one
> sentence) verbatim quotes in quotation marks, each with a paragraph/section/page
> anchor.
>
> **Correction logged during the pin (important):** the phrase **"adequately
> explainable"** — previously attributed to the ECB Guide in the header table
> above and in `_shared-credit-data/docs/NOVELTY-GATE.md` — **does not appear
> verbatim anywhere in the July 2025 ECB Guide** (the only near hit, "adequately
> explaining the most material P&L contributions," is an unrelated market-risk P&L
> sentence). It has therefore been removed from every place it stood in quotation
> marks in this file and replaced with the Guide's actual, verbatim language:
> estimates must be **"plausible and intuitive"** (para 62) and the explanation
> must be **"robust, accurate and actionable"** (para 64). NOVELTY-GATE.md line 14
> still carries the un-sourced phrase and should be corrected there too (flagged,
> outside this file's scope).

---

## The mapping

Each test states: the **supervisory expectation** (confirmed paraphrase), the
**metric** that operationalises it, and **why the metric is a faithful
operationalisation**.

### T1 — Cross-method disagreement on adverse-action reasons
- **Operationalises (EBA/REP/2023/28):** explainability is named a *main
  challenge* for ML-IRB models, and the institution is expected to be able to
  identify the model's principal drivers. If two accepted attribution methods name
  **different** principal reasons for the same rejected applicant, "the
  explanation" is not well-defined and this expectation is not met.
  **Pinned:** *"Another challenge for financial institutions relates to the
  explainability and interpretability of the results of ML models."* (§4.3,
  para 30, p.10); and the recommendation to *"detect which risk drivers influence
  model prediction the most"* (Annex I, p.21) — a determinable set of key drivers
  is presupposed.
- **Operationalises (ECB IMG):** the ECB requires the *explanation itself* to be
  dependable, not method-contingent. Method-dependence of the top-k reasons is a
  direct, measurable threat to that dependability. **Pinned:** the explanation
  *"should be robust, accurate and actionable"* (§9.7.2, para 64, p.24); and the
  explainability tools must enable *"the contribution of the individual key risk
  drivers to each given prediction"* (§9.7.2, para 62(b), p.23). Two methods
  handing an applicant different principal drivers violates "robust". *(The Guide
  does not use the word "determinate"; "robust" is its actual term — see the
  correction note above.)*
- **Metrics (`test_disagreement`):** `rank_overlap_at_k` (feature agreement@k,
  Krishna et al. 2022 definition), `sign_agreement` (do shared salient features
  get the same direction), `mean_kendall_tau` (full-ranking correlation).
  Pre-specified `k ∈ {3, 5}`; computed pairwise across SHAP / gradient /
  occlusion on **rejected** applicants (the population that legally receives
  adverse-action reasons).
- **Why faithful:** overlap@k is exactly "how often would two compliant
  implementations hand the applicant a *different* set of principal reasons".

### T2 — Stability of reasons under resampling / retraining
- **Operationalises (ECB IMG):** internal validation is explicitly told to test
  the *stability of the outcomes under the randomness of training* — which is
  exactly what a bootstrap-retrain measures. **Pinned:** internal validation
  should be *"evaluating the stability and robustness of the outcomes with respect
  to other possible approaches taken, hyperparameters selected and the randomness
  of the training process"* (§9.3, para 43(a), p.19). Reasons that flip on a mere
  refit fail this stability-under-randomness check.
- **Operationalises (EBA/REP/2023/28):** the EBA's principle-based
  recommendations require that ML models' parameters be stable and be monitored,
  not that they be subject to "ongoing monitoring" as a named term (that exact
  phrase is *not* in the report — softened accordingly). **Pinned:** *"the
  parameters of the model should generally be stable"* (Annex I, p.22); the
  recommendations open by conditioning ML use on *"acceptable monitoring,
  validation and explainability of the methodology and of the model outcomes"*
  (Annex I, p.20); and para 34 (§4.4, p.12) states *"ML models should be stable and
  need to remain compliant with the requirements on model changes."* Unstable
  explanations undermine all three.
- **Metrics (`test_stability`):** `rank_stability@k` (top-k overlap, base vs each
  of `B` bootstrap retrains), `kendall_stability` (full-ranking), and
  `global_rank_stability` (Kendall-tau of the global importance ranking). Each
  retrain **re-estimates the scaler and refits the model** on a bootstrap
  resample — an honest retrain, not frozen preprocessing.
- **Why faithful:** it answers "if we re-fit next quarter on comparable data,
  does the applicant's explanation stay put?" — the validation-cycle question.
- **Scope note:** bootstrap retrain measures **estimation variance** (real, and
  computable on Taiwan now). Stability across a genuine **macro-regime boundary**
  is GSE-gated — see T4's shift stub and BUILD-STATUS.md.

### T3 — Monotonicity consistency with economic priors
- **Operationalises (EBA/REP/2023/28 + ECB IMG):** both expect an ML model's risk
  drivers to carry their **economic meaning / rationale** and the estimates to be
  **"plausible and intuitive"** — not to be free-form function approximators. (The
  earlier phrase "consistent with expert/economic judgement" is softened to the
  texts' own words below; neither document uses that exact formula, but both
  ground the substance.) Declared priors here: `PAY_* ↑ ⇒ PD ↑`,
  `PAY_AMT* ↑ ⇒ PD ↓`, `LIMIT_BAL ↑ ⇒ PD ↓`.
  **Pinned (EBA):** staff must assess *"whether the selected risk drivers
  contribute to the risk assessment in line with their economic meaning"* (§4,
  para 19(b), p.8, citing Art. 174(e) CRR); and Annex I recommends institutions
  *"Assess the economic relationship of each risk driver with the output variable
  to ensure that the model estimates are plausible and intuitive"* (Annex I, p.21).
  **Pinned (ECB):** *"the ECB expects institutions to ensure the economic rationale
  of ML-based internal models and their risk drivers"*, consulting *"relevant
  experts from business areas with respect to the business rationale and risk
  contribution"* of the risk drivers (§9.7.2, para 61, p.23); and, per Art.
  179(1)(a) CRR, *"the risk parameter estimates must be plausible and intuitive"*
  (§9.7.2, para 62, p.23).
- **Metrics (`test_monotonicity`):**
  1. `attribution_monotone_consistency` — fraction of priored features whose
     (feature-value, attribution) rank-correlation carries the prior sign (the
     *explanation* is monotone-consistent). Deliberately **not** the sign of a
     single instance's attribution: a benign feature value should receive a
     protective (negative) attribution, which is consistent with a
     monotone-increasing effect, so a point-sign check would be confounded.
  2. `model_response_monotonicity` — method-independent: perturb each priored
     feature in the risk-increasing direction and check the PD change sign. This
     tests the **model**, not an explainer.
- **Why faithful:** it is the direct, quantitative form of "does the model
  respect the sign a credit expert would insist on". `gbm_monotone` (constrained)
  scores 1.000 on both sub-tests — a built-in positive control that the test
  detects enforced monotonicity.

### T4 — Recourse validity, and robustness under retraining (the M3 wedge)
- **Operationalises (ECB IMG model-life-cycle framing + EBA explainability):** an
  adverse-action explanation is only meaningful if it is **actionable** — if the
  named reasons, once remedied, actually change the decision — and if that promise
  **survives the model being updated**. A recourse that a routine retrain
  silently invalidates is a supervisory and consumer-protection failure. This
  **recourse-robustness-under-retraining** axis is the one the nearest competitors
  (Ye & Chen 2025; Shivogo John 2025) do not carry across a real dated
  macroeconomic boundary — M3's designated wedge.
  **Pinned (ECB, actionability):** the explanation *"should be robust, accurate and
  actionable"* (§9.7.2, para 64, p.24). *Honest caveat:* the Guide's footnote 51
  defines "actionable" as the stakeholder being able to *"take an action in the
  context required from him/her (e.g. perform an override)"* — i.e. the **bank's
  human overseer**, not the **rejected consumer**. M3's recourse metric extends
  "actionable" from overseer-action to applicant-action; that extension is ours,
  and is flagged as an analogy rather than a literal supervisory requirement.
  **Pinned (ECB, robustness-under-update):** institutions must *"monitor the
  performance of the component or of the internal model, analyse how the updates
  affect the outputs of the internal model, and assess whether the updates could
  lead to unexpected or undesired changes in the logic of the internal model"*
  (§9.2.2, para 41, p.18) — the direct anchor for checking that a retrain does not
  silently break the promised recourse. **Pinned (EBA, durability):** the report
  recommends analysing the stability *"[of] the relationship between the output
  variable and the drivers in subsequent releases of the model"* (Annex I, p.23).
  *Honest caveat:* neither text contains a consumer-recourse / counterfactual
  clause; the recourse construct is M3's, mapped onto the actionability +
  update-stability expectations above rather than quoted from a "recourse"
  sentence that does not exist in either document.
- **Metrics (`test_recourse`):**
  - `recourse_validity` — fraction of rejected applicants for whom a **bounded,
    actionable** counterfactual (become current on repayments; raise repayment
    amounts to a good-standing reference; **never** touch non-actionable or
    protected features) flips the decision below the model's threshold.
  - `recourse_robustness_retrain` — of those valid counterfactuals, the fraction
    **still approved** under `B` bootstrap-retrained models (estimation variance;
    REAL on Taiwan).
  - `recourse_robustness_shift_STUB` — the same, under a model retrained on a
    **shifted sub-population** (the base model is trained on the full population;
    recourse is re-checked under a model retrained on the older, AGE>=median, half
    — AGE is protected and excluded from features, so this is a pure population
    shift that leaves the schema intact). This is a **labelled stand-in** for the
    GSE temporal-regime arm, **not** the Q1 headline.
- **Why faithful:** it converts the abstract expectation "explanations must be
  meaningful and durable" into "the recourse we hand the applicant today keeps
  working after we retrain".

---

## Coverage table (test → refs → status)

| Test | EBA/REP/2023/28 | ECB IMG Jul-2025 | Computable on Taiwan NOW | GSE-gated part |
|---|:---:|:---:|:---:|---|
| T1 disagreement | ✓ para 30, p.10 (explainability = main challenge) + Annex I, p.21 (identify key drivers) | ✓ para 64, p.24 (explanation "robust, accurate and actionable") + para 62(b), p.23 | **yes** | — |
| T2 stability | ✓ Annex I, p.22 ("parameters … should generally be stable") + para 34, p.12 | ✓ para 43(a), p.19 (stability under "randomness of the training process") | **yes** (estimation variance) | cross-regime stability |
| T3 monotonicity | ✓ para 19(b), p.8 ("economic meaning") + Annex I, p.21 ("plausible and intuitive") | ✓ para 61, p.23 ("economic rationale") + para 62, p.23 | **yes** | — |
| T4 recourse validity | ✓ Annex I, p.23 (durability of output–driver relation) | ✓ para 64, p.24 ("actionable" — overseer, extended by us) | **yes** | — |
| T4 recourse robustness / retrain | ✓ Annex I, p.23 | ✓ para 41, p.18 (monitor how updates change the model's logic/outputs) | **partial** (bootstrap only) | temporal-regime robustness (the wedge's headline) |

Legend: ✓ = maps to a verbatim, paragraph-anchored sentence in that document
(pinned 2026-07-18; page numbers are PDF-viewer pages; the 2026-08 verification
pass A8 found every ECB clause one PDF page later than pinned here, and the
manuscript carries the corrected pages). "GSE-gated" = needs Freddie/Fannie
loan-level data (registration-walled; see
`_shared-credit-data/docs/DATA-ACCESS.md`).

**Honest disclaimer (unchanged, load-bearing).** Both supervisors published
**principles, not a quantitative battery**: neither EBA/REP/2023/28 nor the ECB
Guide contains a numeric explanation-evaluation protocol, a disagreement@k
threshold, a stability tolerance, or a recourse test. M3 supplies those tests; the
regulatory text supplies only the *expectation* each test operationalises. Every
map above is "our metric for their principle," never "their metric." No regulatory
number, threshold, or battery is claimed to exist, and no sentence is placed in
quotation marks that is not verbatim in the cited PDF at the cited anchor.
