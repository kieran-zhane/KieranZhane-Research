# Novelty gate — methods trio (run 2026-07-18)

Independent freshness/nearest-neighbour search before any pipeline effort. Verdict: no
paper is dead; two of three are *narrowing* and need explicit, specific differentiation in
the intro or a reviewer will call them derivative. Full reasoning below; this file is the
durable record the G3 nearest-neighbour gate points to.

## Confirmed facts the papers rely on
- **EBA ML-IRB follow-up** is real: *EBA/REP/2023/28*, 4 Aug 2023. Names explainability as a
  *main* challenge; principle-based recommendations; NO quantitative explanation-evaluation
  protocol. (M3's "text exists, no battery operationalises it" framing holds.)
  URL: https://www.eba.europa.eu/sites/default/files/document_library/Publications/Reports/2023/1061483/Follow-up%20report%20on%20machine%20learning%20for%20IRB%20models.pdf
- **ECB Guide to Internal Models**: latest revision **July 2025** (supersedes Feb 2024).
  Expects ML risk estimates "plausible and intuitive" (para 62) and explanations
  "robust, accurate and actionable" (para 64) within a model-life-cycle/validation framing
  (the phrase "adequately explainable" is NOT in the July 2025 Guide — verified absent
  against the source PDF 2026-07-18; earlier drafts wrongly attributed it to the ECB);
  principle-level, not a test battery.
  URL: https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.supervisory_guide202507.en.pdf
- **TableShift** (Gardner et al., NeurIPS 2023 D&B, arXiv:2312.07577) contains ONE credit
  task — task #11 **FICO HELOC** repayment — but the shift is a single *non-temporal*
  covariate-domain split, not GSE mortgage, not multi-crisis. Biggest M2 pre-emption; does
  not close M2.

## M1 — conformal PD under regime shift · gap: OPEN (healthiest)
Nearest neighbours:
- **Lee 2026**, arXiv:2601.00908 — CP coverage collapse under temporal shift; ACI +
  quarterly retraining + SHAP-concentration as vulnerability predictor. Non-credit data.
  *Closeness: moderate — the methodological template, executed on the wrong domain. The
  single biggest freshness threat.*
- Tibshirani, Foygel Barber, Candès, Ramdas 2019 (NeurIPS) — weighted-CP under covariate
  shift. *Method, not application (far).*
- Gibbs & Candès 2021 (NeurIPS) — Adaptive Conformal Inference. *Method M1 benchmarks (far).*
- Schmitt 2026, arXiv:2602.03903 — "Taming tail risk: regime-weighted conformal calibration
  for nonstationary value-at-risk"; finance but market/VaR losses, not credit PD. *Moderate-far.*
- Cox-PH + conformal default-probability intervals (~2024-25, Brier 0.158) — closest
  credit-specific conformal work; survival-time UQ, not coverage across macro regimes.
  *Moderate — PIN THIS EXACT CITATION before drafting.*

Repositioning: cite Lee 2026 as the direct methodological precedent; differentiate on
**domain (GSE consumer/mortgage PD) + regime taxonomy (GFC/COVID/2022-24) + first coverage
evaluation of split vs weighted/ACI/Mondrian CP across defined macro-regime boundaries** —
not "CP under shift," which is taken.

## M2 — CreditShift benchmark · gap: NARROWING
Nearest neighbours:
- **TableShift** (above) — *close/overlapping.* Credit already lives in a WILDS-style
  tabular shift benchmark. Daylight = GSE mortgage + temporal crisis regimes + multi-crisis.
- **Risks (MDPI) 14(4):95, 2026** — rolling-forward temporal eval on loan-level data,
  high- vs low-default regimes, cost-sensitive metrics. *Close — but an evaluation
  methodology on one dataset, NOT a released reusable benchmark suite/leaderboard.*
- arXiv:2602.00120 (2026) — Fannie Mae ML with strict temporal split. *Modelling, not a
  benchmark (moderate).*
- Drift-Resilient TabPFN, arXiv:2411.10634 / NeurIPS 2024. *Moderate-far.*
- WILDS (Koh et al. ICML 2021) — the paradigm M2 invokes; no credit task. *Far, inspiration.*

Repositioning: position CreditShift as a **released, versioned benchmark ARTIFACT (splits +
build scripts + leaderboard) on GSE data spanning GFC/COVID/rate-shock** — explicitly
distinct from (a) TableShift's single non-temporal HELOC task and (b) the Risks-2026
methodology. A generic "temporal credit eval" framing will NOT survive review.

## M3 — regulator-aligned XAI battery · gap: NARROWING
Nearest neighbours:
- **Ye & Chen 2025**, arXiv:2511.04980 — five-dimensional XAI evaluation framework for
  credit (Prosper data; US-anchored OCC/CFPB/FCRA). No stability-under-retraining, no
  cross-method disagreement quantification, no EBA/ECB mapping. *Close — most direct
  competitor.*
- Mougan, Kanellos, Gottron 2021 (ECML-PKDD ws) — XAI desiderata tied to ECB systems.
  *Moderate-close — nearest on the ECB-anchor axis.*
- **Shivogo John 2025**, arXiv:2511.03807 — fair+explainable credit under concept drift;
  explanation stability under retraining (cosine, Kendall-τ) + counterfactual robustness.
  *Close — pre-empts the stability-under-retraining dimension.*
- arXiv:2509.01409 (2025) — explanation stability in cost-sensitive credit scoring.
  *Moderate-close.*
- Krishna et al. 2022, arXiv:2202.01602 — the disagreement problem (12 methods, 40
  datasets). *Method source, cite as such, not a competitor.*
- Lin & Wang, *Risks* 2025 — SHAP stability, credit-card default. *Moderate.*

Repositioning: the individual axes and a US-anchored credit-XAI framework already exist.
M3's honest contribution = **the COMBINATION as one battery mapped explicitly to EU
supervisory text (EBA/REP/2023/28 + ECB Guide July 2025), with recourse-robustness-under-
retraining as the least-covered axis.** NOT "first XAI evaluation for credit."

## Programme-level read
M1 is the clear lead (open, and the backbone the other two reuse). M2 and M3 each have a
competitor published within the last ~9 months — proceed, but the intro of each must do the
differentiation explicitly. This mirrors the whole programme's finding: honest positioning
beats novelty claims. Sequencing implication: **build M1 first and hardest.**
