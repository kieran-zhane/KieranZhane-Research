# CreditShift (UK-M2) — build-script skeleton

A **released, versioned benchmark of credit-model robustness across regime change**
(GFC / COVID+forbearance / 2022–24 rate shock), shipped the only way the GSE
licences allow: **as deterministic build scripts, never as data or split files.**
This directory is the licence-compliant harness — the split *rule* and the metric
*suite* — that every user runs against **their own** registered Freddie/Fannie
download to reproduce byte-identical regime splits and score a baseline zoo.

> **Positioning (NOVELTY-GATE.md, M2).** CreditShift is *not* "a temporal credit
> eval." It is a released benchmark **artifact** — versioned splits + build scripts
> + a baseline zoo + a standardized metric suite — on the GSE panels spanning three
> distinct crises. It is explicitly distinct from (a) **TableShift**'s single
> non-temporal FICO-HELOC task and (b) the *Risks* 2026 rolling-forward *methodology*
> (an eval on one dataset, not a reusable suite). A generic framing will not survive
> review; the intro must do this differentiation explicitly.

---

## Status (read first)

**UK-M2 is DATA-HARD-BLOCKED.** Its whole contribution *is* the multi-crisis GSE
span, and **no no-registration dataset spans even two regimes** (see
`../../_shared-credit-data/docs/DATA-ACCESS.md` §4). So:

- Everything here **runs now** only in `--synthetic` mode, on a synthetic
  multi-regime panel from the shared `data.generate_regime_panel`. **Every number
  it prints is a stub validation of the machinery — NOT a benchmark result.**
- The real benchmark numbers require a **licensed GSE download** (a user-side
  registration; this workspace has none). The GSE loader ships as an unexercised
  recipe. Full real-vs-gated breakdown: **`BUILD-STATUS.md`**.

Never present a synthetic CreditShift number as an empirical result.

---

## The two scripts

| script | what it does | licence-critical property |
|---|---|---|
| `build_splits.py` | Turns a licensed Freddie SFLLD download into **fixed, versioned regime splits**: origination-date → regime, loan-id → train/cal/test fold. Emits a content-hash manifest. | Ships **a rule, not data.** Fold assignment is a one-way hash of the loan id — no ID→split list is stored, so nothing that could reconstruct the dataset leaves the user's machine. |
| `baselines.py` | The **baseline zoo** (logistic scorecard · GBM · small MLP · +XGBoost/LightGBM if present) + the **standardized metric suite**: AUC decay, ECE decay, and split-CP **coverage** decay across regime boundaries. | Reuses UK-M1's `conformal.SplitConformal` and `metrics.py`, and the same `build_splits.assign_fold` hash a real build uses. |

Both import the shared conformal-credit library from `../../_shared-credit-data/code`
(added to `sys.path` at the top of each script).

---

## How the split rule works (the compliant design)

The Freddie/Fannie Terms permit publishing "Derived Products" but forbid anything
that can "derive or recreate any part of the … Dataset." A materialised
loan-id → split table is legally grey (DATA-ACCESS.md §2.3). CreditShift therefore
ships **two pure functions of data the user already holds**:

1. **Regime assignment** — `assign_regime(orig_yyyymm, rule)` maps each loan's
   origination month to `{GFC, COVID, RATE_SHOCK, OTHER}` by the rule's fixed,
   non-overlapping calendar windows (v1: GFC `2005-01…2008-12`, COVID
   `2018-01…2020-12`, RATE_SHOCK `2021-01…2023-06`; 36-month default horizon).
   Origination-cohort windows are chosen so the macro shock falls inside each
   cohort's fixed post-origination horizon.
2. **Fold assignment** — `assign_fold(loan_id, rule)` maps each loan id to
   `{train, cal, test}` by a **fixed sha256 hash** of the id (salt `creditshift/v1`,
   fractions 0.50/0.25/0.25). Deterministic, stateless, reproducible from the id
   alone — so **no ID list is ever stored or shipped.**

The `SplitRule` dataclass **is** the benchmark's redistributable artifact
(serialised to `data/processed/SPLIT_RULE.json`). Its `version` and `rule_hash`
pin the exact splits; results are comparable only within one rule version.

**Manifest.** A run writes a content-hash manifest: per `(regime, fold)`, the row
count and a one-way `sha256` over the sorted loan ids. sha256 is not invertible, so
this lets a user *verify* two builds are byte-identical without exposing any id.
For a **synthetic** run the manifest is data-free and publishable
(`data/processed/splits_manifest_synthetic.json`). For a **GSE** run it is a
**local receipt only** (written under `data/processed/_local/`, gitignored — see
LICENCE below).

---

## Run it now (synthetic — the only runnable mode here)

```bash
VENV=../../_shared-credit-data/.venv/bin/python

# 1. Build & manifest the regime splits on a synthetic panel (proves the rule runs)
$VENV build_splits.py --synthetic
#    -> data/processed/SPLIT_RULE.json                 (the rule = recipe)
#    -> data/processed/splits_manifest_synthetic.json  (content-hash manifest)

# 2. Baseline zoo + AUC/ECE/coverage decay table (proves the metric suite runs)
$VENV baselines.py
#    -> baselines_out.txt, figures/Figure_1_regime_decay.png
```

Synthetic-run highlights (stub validation, not benchmark numbers): the fold hash
lands ~50/25/25 within every regime and is byte-identical on rebuild; and across
the synthetic regime boundary every model in the zoo **holds ~0.90 CP coverage in
the reference regime and loses ~0.10 into the crisis regime, with ECE rising
~0.02→0.32 while AUC barely moves** — the discrimination-only view a scorecard
review would report looks *fine* exactly where calibration and coverage fail. That
three-way split is what CreditShift measures.

---

## Run it for real (once you have the GSE data)

1. **Register and download** (user-side; DATA-ACCESS.md §2.1). Freddie SFLLD via
   *Clarity Data Intelligence* → Standard dataset by origination year (origination
   `historical_data_*.txt` + performance `historical_data_time_*.txt`). Fannie via
   *Data Dynamics* is the recommended cross-GSE check.
2. **Verify the file layout.** SFLLD files are pipe-delimited and **headerless**;
   column positions live in `FreddieSchema` with documented defaults. Confirm the
   indices against the current "File Layout" PDF before trusting a build — layouts
   change across vintages. A layout change is a one-line config edit, not a code
   change.
3. **Build:**
   ```bash
   $VENV build_splits.py \
       --freddie-orig /path/historical_data_2007Q1.txt \
       --freddie-perf /path/historical_data_time_2007Q1.txt
   ```
   → the split frame + a **local** manifest under `data/processed/_local/`.
4. **Score:** point `baselines.py` at the built frame (swap `synthetic_frame` for
   the real frame; the metric suite is unchanged) and read the decay table.
5. **Position** the results within model-risk regulation (SR 11-7, ECB TRIM) per
   the SPEC.

---

## LICENCE — ship scripts, never data or splits

Adapted from `../../_shared-credit-data/docs/DATA-ACCESS.md` §2.1–2.3. Binding on
this repo and on every downstream user:

- **The GSE data is licensed and account-gated.** Freddie/Fannie Terms **prohibit
  redistributing the data** in any format without a separate distribution
  agreement. Registration is **free but mandatory** and is a **user-side action** —
  this repo never performs or bundles it.
- **This benchmark ships the RULE, never the data or the splits.** What may live in
  the repo: the scripts, `SPLIT_RULE.json`, and *synthetic* manifests. What must
  **never** be committed or shared: any GSE rows, any materialised split frame, any
  loan-id list, or any manifest built from licensed data (it is a local receipt;
  `.gitignore` blocks `data/processed/_local/` and `data/raw/`).
- **Every downstream user must independently register with the GSEs.** CreditShift
  lowers the cost of *re-engineering* comparable splits, **not** the cost of
  *access*. That is the deliberate, licence-clean design — not a limitation to work
  around.

---

## Reuse from the shared library (`../../_shared-credit-data/code`)

`data.generate_regime_panel` (synthetic panel + ground-truth PD) · `models`
(base learners, `predict_proba_matrix`) · `conformal.SplitConformal` (the
coverage-decay metric) · `metrics` (`auc`, `ece`, `marginal_coverage`,
`group_coverage`). See that directory's `README.md` for the `(X, y, meta)` data
contract a real GSE frame must satisfy — `build_splits.load_freddie_frame` emits
exactly it.
