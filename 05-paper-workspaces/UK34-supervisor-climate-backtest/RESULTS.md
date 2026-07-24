# UK-34 RESULTS - the publication-standard registry (G2)

**Reframed candidate.** Stage-0 returned an honest FAIL on the original five-supervisor
comparative backtest (2 scoreable legs of a required 3; `STAGE0.md`). Per the fallback
pre-committed in the scout file and recorded in the wave-3 index, the paper is now the
publication-standard registry: what supervisory climate exercises would need to publish
to be backtestable, measured on the five exercises' own public documents, with the two
scoreable legs' first-cut confrontations as the demonstration that the standard bites.

All numbers below are computed by the pipeline in `code/` on the six supervisor PDFs on
disk (provenance and hashes: `data/raw/MANIFEST.md`), the EBA transparency vintages on
disk in the UK-19 workspace, UK-8's processed CSVs on disk, and one cached live Eurostat
API pull. Nothing is estimated, assumed or carried over from Stage 0 except where an
import is explicitly declared.

Scripts, all SEED=0 and deterministic, run in order:
`01_index_spec.py` (pre-registration, runs before any scoring), `02_document_scoring.py`
(1s, quoted-passage scoring), `03_ecb_digitise.py` (2s, vector digitisation and
certificates), `04_realisation_panels.py` (registers; live pull cached on first run),
`05_confront.py` (1s, both confrontations, exact inference), `06_attack.py` (the two
pre-registered attacks). Full pipeline re-runs end to end in about 5 seconds from cache
and reproduced identical figures on a second run.
Machine-readable outputs: `results/index_spec.json`, `results/scoring.json`,
`results/ecb_digitisation.json`, `results/realisation.json`,
`results/confrontation.json`, `results/attack.json`.

---

## The statistic named before the attack

The abstract-carrying statistic, named and fixed in `01_index_spec.py` before any
document was scored and before any confrontation was computed, is the number of the five
first-generation supervisory climate exercises (CBES, ECB 2022 CST, Fed pilot CSA,
BoC/OSFI pilot, APRA CVA) whose scoreability index is exactly zero. The index of an
exercise is the maximum over its published projection arms of the product
G x H x C x R of four graded criteria derived from the generic requirements of the
backtesting and forecast-evaluation literature (an ex-ante quantified prediction at a
stated resolution; an elapsed evaluation window; a verifying observation that exists
without reconstructing an unpublished counterfactual; an outcome register at the
projection's own resolution; named bases Kupiec 1995, Basel Committee 1996, Diebold and
Mariano 1995, Mincer and Zarnowitz 1969, Gneiting and Raftery 2007, all to be
re-verified at G3). Grading levels are generic publication forms: 1.0 machine-readable
table, 0.5 chart-only or convention-dependent, 0 absent. Every criterion score of every
exercise must be reproducible from a quoted passage verified verbatim in the PDF text,
or the headline is void.

## Finding 1 (headline) - 3 of 5 exercises score zero; the maximum index achieved is 0.25 of 1.0

| exercise | best-scoring arm | G | H | C | R | index | binding zeros |
|---|---|---:|---:|---:|---:|---:|---|
| CBES | sectoral 30-year cumulative impairment (Chart 4.4) | 0.5 | 0.5 | 1.0 | 1.0 | 0.25 | none |
| ECB 2022 CST | short-term disorderly sectoral losses by 2024 (Chart 14) | 0.5 | 1.0 | 0.5 | 1.0 | 0.25 | none |
| Fed pilot CSA | transition module PD paths 2023-32 (Figure 10) | 0.0 | 0.0 | 1.0 | 1.0 | 0.00 | G, H |
| BoC/OSFI pilot | sectoral PD change vs baseline, nodes 2030/2040/2050 | 0.5 | 0.0 | 0.0 | 1.0 | 0.00 | H, C |
| APRA CVA | ANZSIC-division loss rates, changes 2030 to 2050 | 0.5 | 0.0 | 1.0 | 0.5 | 0.00 | H |

Zero set: Fed, BoC/OSFI, APRA. The count 3 of 5 carries a Wilson 95 per cent interval of
[0.231, 0.882] on the share, reported per programme rule; note the five exercises are
the census of the first generation, not a sample from it, so the interval is a
formality. No exercise achieves more than 0.25 of the attainable 1.0: even the two
partially scoreable exercises published their sectoral projections chart-only (G = 0.5),
and each carries one further half-graded criterion (CBES a horizon confrontable only
under UK-8's ordinal-stability convention; the ECB a chart whose title leaves
level-versus-excess-over-baseline ambiguous). All 19 quoted passages behind these cells
verified present in the PDF text, 0 failures (`02_document_scoring.py`).

## The attack and its outcome: WEAKENED (both attacks), headline restated below

### Attack 1 - construction: is the index built so the two scoreable legs win by definition?

Pre-registered in `01_index_spec.py` with a decision rule; run in `06_attack.py`.

- T1 leave-one-criterion-out: dropping G, C or R changes nothing; dropping H flips APRA
  (and only APRA) to nonzero. H is binding for all three zeros and uniquely binding for
  APRA.
- T2 degeneracy: the horizon criterion ALONE reproduces the graded zero/nonzero
  partition of the five ({H > 0} = {CBES, ECB}). No other single criterion does (G alone
  passes 4, C alone passes 4, R alone passes 5). This is the attack's real hit: on this
  sample the four-criterion gate is one-dimensional, and the criterion that carries it
  is a pure publication choice (whether any published node lies near-term).
- T3 strictness lattice: graded 3 of 5 zero; strict H (no auxiliary conventions) 4 of 5,
  only the ECB nonzero; requiring machine-readable publication (chart-only scores 0)
  5 of 5, no exercise backtestable to publication standard. Zero-count range [3, 4, 5].
  Chart-only credit at 0.25 or 0.75 instead of 0.5 leaves the zero set unchanged.
- T4 out-of-sample: the unchanged rubric applied to a sixth exercise (ACPR 2020 pilot,
  not among the named five) scores index 0 via H, consistent with the Stage-0 calendar
  fact that its first projection interval ends 2035.
- T5 reproducibility: 19 of 19 quoted passages verified; and the graded nonzero set
  {CBES, ECB} exactly equals the set of exercises whose first-cut confrontation actually
  computes in `05_confront.py` (7 and 9 cells), the only external check the index can be
  put to.

Outcome per the pre-registered rule: WEAKENED, not overturned. The index is not
tailored (T4, T5, grading insensitivity), but its gate collapses to the horizon
criterion on this sample, and the strictness lattice turns the headline count into a
range. The four-factor structure grades severity (the Fed fails three ways, BoC/OSFI
two, APRA one) and dictates the per-exercise fix, but it does not gate
multi-dimensionally on these five documents.

### Attack 2 - the ECB first cut must carry its MDE and be a capacity demonstration, not a verdict

- The pre-registered digitisation certificate at its deliberately conservative stress
  level (bar tops jittered +-0.75 pt, about +-6 bp, on 20,000 seeded draws) FAILED:
  section-ranking stability 0.358 against the 0.95 threshold, because four adjacent
  section pairs sit within 2.0-6.3 bp of each other (A-C gap 2.24 bp, G-E 2.0 bp,
  F-G 4.8 bp, H-D 6.3 bp). At vector-precision jitter (+-0.15 pt, still 9 times the
  0.134 bp calibration residual of the exact path coordinates) stability is 0.978,
  above threshold. Consequence applied, both certificates on the record: all full
  section-ranking statements are voided; only rank-correlation objects with the stress
  interval propagated are reported.
- Exact permutation inference (full enumeration) replaces the Stage-0 sampled criticals:
  the exact two-sided alpha 0.05 critical |rho| is 0.700 at n = 9 (not the 0.667 the
  Stage-0 script produced with a 200,000-draw quantile convention), 0.738 at n = 8,
  0.786 at n = 7, 0.900 at n = 5.
- The confrontation grid (Finding 2) has maximum |rho| = 0.500; no cut reaches its exact
  MDE floor; zero of 20,000 stress draws produce a |rho| reaching 0.700.

Outcome per the pre-registered rule: WEAKENED. The leg survives, but only as a capacity
demonstration: the confrontation computes, its uncertainty is quantified, and no verdict
in either direction is available at the published granularity. The failed stress
certificate is retained on the record and the near-ties it exposed are themselves a
registry finding: even the best-published first-generation exercise resolves its own
sectoral ordering only to within a few basis points at chart precision.

### The headline as it must now be stated (least favourable cut, standing rule)

3 of 5 first-generation exercises score zero under the graded rubric (maximum index
achieved 0.25 of 1.0); the zero/nonzero gate is carried entirely by the horizon
criterion on this sample; under a strict horizon reading the count is 4 of 5, and
requiring machine-readable publication makes it 5 of 5. The two nonzero legs'
confrontations compute (7 and 9 cells) but sit below exact MDE floors of 0.786 and
0.700, so the index separates publication forms, not informativeness.

## Finding 2 - the ECB first-cut confrontation (capacity demonstration, verdict withheld)

Chart 14 digitised from the PDF vector layer (`03_ecb_digitise.py`): 22 bars recovered
exactly (18 rectangles, 2 closed polygons), axis calibration by least squares on the
seven printed labels, maximum label residual 0.134 bp, in-text anchor passed (the four
sectors the report names at more than 200 basis points, refined petroleum 533.6, mining
343.0, minerals 272.7, land transportation 239.4, all exceed 200).

Realisation register A (`04_realisation_panels.py`): EBA transparency NACE template
(item x21301), 76 euro-area (EA19) banks reporting the breakdown at both 2021-12
(TE2022) and 2024-12 (TE2025), fixed bank set, all 19 NACE sections; the confrontation
uses the 9 sections the ECB's 22 sectors map to (A, B, C, D, E, F, G, H, L; concordance
pre-registered at Stage-0). Register B: Eurostat sts_rb_q BKRT index (2021=100), EA20,
5 joinable activity groupings.

| cut | n | rho | exact p | exact critical (MDE) |
|---|---:|---:|---:|---:|
| primary: unweighted mean aggregation vs EBA delta NPE ratio 2021-12 to 2024-12 | 9 | -0.367 | 0.336 | 0.700 |
| median aggregation vs EBA delta NPE | 9 | -0.500 | 0.178 | 0.700 |
| mean aggregation vs EBA delta impairment ratio | 9 | -0.267 | 0.493 | 0.700 |
| drop L (real estate) | 8 | -0.095 | 0.840 | 0.738 |
| Eurostat bankruptcy index change 2022-24 vs 2021 | 5 | +0.100 | 0.950 | 0.900 |

Stress-draw propagation of the primary rho (20,000 seeded draws at the failed
certificate's +-6 bp jitter): 95 per cent interval [-0.467, -0.333], full range
[-0.567, -0.333]; share of draws reaching the 0.700 critical value: 0.0000.

Framing, per the pre-registered rule: capacity demonstrated, verdict withheld. The
point estimates lean negative (sectors the ECB projected to lose most, mining above
all, are the sectors whose non-performing ratios fell most through the energy-price
windfall years), but at n = 9 nothing below |rho| = 0.700 is distinguishable from
noise, and this paper does not claim otherwise in either direction. The pre-registered
Chart 7 income-share weighting variant was DROPPED by its own order-check guard: the
digitised Chart 7 bar order does not reproduce the report's narrative of the three
largest income shares, so an unambiguous bar-to-sector assignment is not available and
no weighted number is reported.

## Finding 3 - the CBES leg (imported from UK-8, integrity-checked)

Recomputed from UK-8's processed CSVs on disk: levels rho -0.321 (UK-8 published
-0.321), rates rho +0.036 (UK-8 published +0.04). Convention lattice range including
UK-8's baseline family: [-0.714, +0.143], n = 7, exact critical |rho| 0.786. Verdict
imported unchanged: the CBES Late Action sectoral ranking was not positively
informative about near-term realised insolvency stress, the sign does not survive trend
or rate conventions, and no cell of the lattice reaches the MDE floor.

## Finding 4 - the criteria matrix grades severity and dictates the fix per exercise

The three zero-index exercises fail differently: the Fed pilot fails granularity and
horizon together (participant-average PD for two portfolios, window 2023-32, physical
module conditional on a hypothetical 2023 hurricane); BoC/OSFI fails horizon and
anchoring (earliest published node 2030, all outputs percentage changes in PD against
an unpublished 2019-policies baseline); APRA fails horizon alone on its sector arm (the
Delayed Transition scenario equals current policies until 2030 by construction) plus
register existence on its SA4 regional arm (no open bank-loss register exists at SA4).
The universal minimal fix is a single publication choice, an elapsed-horizon numeric
node, because H gates everywhere; the full standard (machine-readable, near-term node,
level-anchored, register-matched) is met by none of the five, which is the registry
paper's constructive point: the attainable maximum today is 0.25, and every criterion
of the standard is already satisfied by at least one exercise, so the standard is
demonstrably feasible piecewise.

## Finding 5 - G1 register deliverables (built and reusable)

- EBA section realisation panel: `data/processed/eba_section_realisation.csv`, 19 NACE
  sections, fixed set of 76 EA19 banks, NPE and impairment ratios at 2021-12 and
  2024-12. Largest NPE improvements 2021-12 to 2024-12: R (-3.90 pp), I (-3.40 pp),
  B (-1.84 pp), H (-1.81 pp); deteriorations: L (+0.80 pp), Q (+0.70 pp), D (+0.21 pp).
- Eurostat bankruptcy realisation: `data/processed/eurostat_bkrt_grouping.csv`, BKRT
  index change 2022-24 vs 2021 by grouping: B-E +42.6, F +46.0, G +47.9, H +62.9,
  K-N +53.3, I +73.9, J +61.7, P-S +89.8 per cent (economy-wide B-S +50.1).
- Digitised projection: `data/processed/ecb_chart14_sectoral.csv` (22 sectors, bp of
  REA, per-sector stress sd about 3.6-3.8 bp) and the 20,000-draw stress matrix for
  propagation.
- Concordances: ECB 22 sectors to NACE sections (Stage-0, re-used unchanged); ECB
  sections to Eurostat groupings (in `05_confront.py`).

## Provenance, caveats and known limits

- Documents. Six supervisor PDFs on disk, hashes and source URLs in
  `data/raw/MANIFEST.md`; anchor checks 16/16 at Stage-0 and 19/19 quoted passages at
  G2. Registers: EBA transparency vintages on disk in UK-19 (no new download); UK-8
  processed CSVs on disk; one Eurostat API pull cached as
  `data/raw/eurostat_sts_rb_q_ea20_since2020.json`. No account, wall or CAPTCHA
  anywhere; total new downloads well under 1 MB.
- The index is a census instrument, not an inference: n = 5 exercises is the population
  of the first generation; the Wilson interval is reported by programme rule but carries
  no sampling interpretation. RQ3-style design comparisons remain descriptive.
- The ECB confrontation's known mismatches, all recorded rather than smoothed: the EBA
  transparency population (76 EA19 banks with the NACE breakdown) is not the CST's
  41-bank bottom-up Module 3 aggregate; the delta NPE stock ratio is not cumulative
  loan losses; Chart 14's title leaves level-versus-excess ambiguous (that ambiguity is
  itself scored, C = 0.5, and is a registry finding). These are exactly why the leg is
  a capacity demonstration.
- The activation question (whether 2022-24 resembled the disorderly-transition shock)
  is a design property recorded in the registry (RQ2), not a scored gate here; no
  informativeness verdict is issued that would require it.
- The CBES horizon cell (H = 0.5) depends on UK-8's pre-registered ordinal-stability
  convention; the strict reading is 0 and is carried through attack 1's strict variant
  (4 of 5). Both readings are in the abstract range.
- The stress certificate failure is retained on the record; ranking statements about
  the ECB section aggregates are voided and never quoted; only rho objects with the
  propagated interval appear.
- Stage-0's critical-rho figures (0.667 at n = 9, 0.750 at n = 7) were 200,000-draw
  quantile approximations; the exact enumerated criticals used here are 0.700 and
  0.786. The Stage-0 numbers should not be quoted again.
- References named for the rubric's literature basis are classics of the backtesting
  and forecast-evaluation literature, cited from memory at G2; the G3 sweep must
  re-verify them and re-run the mandatory novelty search (ex-post exercise evaluations)
  before any first-mover claim is drafted. The wave-3 in-session scan found no
  incumbent but was interrupted; that caveat stands.
- What the design cannot support: any informativeness verdict on any exercise (all
  confrontations sit below exact MDE floors); any causal claim about why supervisors
  chose these publication forms; any scoring of the Fed, BoC/OSFI or APRA legs before
  their windows open (2031 at the earliest, per the Stage-0 forward register).
- Determinism. SEED=0 throughout; the only stochastic elements are the certificate and
  propagation draws from a seeded generator. Second run reproduced identical figures.
