# UK-37 second full application: ANALYST A run report

Round 4, adversarial protocol v2. Scope: the second full application only, attacks M30 to
M33, on the Central Bank of Ireland Residential Mortgage Arrears and Repossessions panel.
The primary MLAR series, the nine re-registered attacks and every certified claim are
outside this scope and were not touched. One procedural note: I ran `git status` once to
confirm no file I own was contended. No other git command was run and nothing was staged,
committed or pushed.

Code `code/meas/second_application.py`. Results `results/measurement_second.json`. Shared
venv, Python 3.13.11, SEED 0. Two consecutive runs produce byte-identical JSON apart from
the timestamp. `code/meas/meascore.py` was neither imported nor called nor edited; its
sha256 is `ca6a5228e301e173ecabf4558322290f9799b2bf557c42b980b67b8db3be4013` before and
after this run. The restriction procedure is not exercised here because the second
application is not admissible, which is the whole finding.

## Headline

| item | verdict |
|---|---|
| CONDITION A of amendment A8 | **NOT SATISFIED** |
| M30 step 2 as amended by A7 | **OVERTURNED**, admissible on both controls |
| M31 | **OVERTURNED**, admissible on both controls |
| M32 | **VOID** by the section 6 coupling |
| M33 | **OVERTURNED**, cardinality 1 |
| second full application | **DELETED** on the documentation branch of SPEC section 3.3 |

No Irish contrast, segment, bridge, dispersion, floor outcome or terminal state was
computed. Amendment A8.4 forbids all of them while CONDITION A is unsatisfied, and the
instruction to stop rather than assemble a panel on undated segments was followed.

## 1. What changed since the certified round, and what did not

Certification defect 4 recorded that section 3.3 had fired on a collection gap: the
chronology's segmentation-critical entries carried empty quotation strings and no download
had been made. **That gap is repaired.** Twenty Central Bank of Ireland documents are now on
disk under `data/raw/cbi-docs`, 186 PDF pages and 3,195,848 extractable characters, and
`data/processed/cbi_chronology.json` carries twenty entries of which nineteen quote the
publisher's own words against a dated quarter.

I re-verified every quotation mechanically against the on-disk sources rather than trusting
the collector's own `verified_verbatim_in_source` flags: 19 of 19 main quotations and 8 of 8
corroborating quotations found verbatim, after normalising quotation marks, dashes and
whitespace, **in the exact file each entry names**, with no failures.

So the collection gap is closed on evidence. **The deletion nonetheless stands, and now for
the reason the SPEC actually registered.**

## 2. CONDITION A, checked first, as instructed

CONDITION A: a second full application on `Entity Group` is admissible only if the
publisher's own published documentation dates the completion of the non-bank reporting
population phase-in to a quarter.

Four entries are classed SEGMENTATION-CRITICAL. Three are dated by the publisher: the first
arrears duration bucket regime at 2012Q3, the second at 2019Q3, and a bank to non-bank
reclassification at 2014Q2. **The fourth, the non-bank reporting population phase-in, has an
empty quotation and a null date.** It is the one the estimand splits on.

I re-ran the search rather than accepting the collector's negative. Over the searchable
corpus:

- 12,982 occurrences of a non-bank token family (`non-bank`, `retail credit firm`,
  `credit servicing firm`, `unregulated loan owner` and variants).
- 3 occurrences of any phase-in token family across 21 registered patterns
  (`reporting population`, `phased in`, `commenced reporting`, `included for the first
  time` and the rest).
- **1 sentence in the entire corpus contains both a non-bank token and a phase-in token.**
  It is the Explanatory Notes' present-tense definition of the reporting population, and it
  carries no date.
- **0 sentences contain a non-bank token, a phase-in token and a date token.**

CONDITION A verdict: **NOT SATISFIED**, on a reproducible search and not on an absence of
effort.

Limitation, recorded rather than smoothed over. My search covers 19 of the 20 documents on
disk: `cbi_2026q1_release.pdf` is a Microsoft Print To PDF output with no text layer, nine
pages of images and vector drawings, and no OCR is available in the shared venv. Separately,
the collector states a search over 53 quarterly releases but 16 release PDFs are on disk, so
the wider archive negative is cited from the chronology, not re-established here.

## 3. M31, run as registered, controls before the real case

The quoted-token check: the quotation itself must carry `Q[1-4] 20dd`, `20dd Q[1-4]`, or a
month name plus year mapping to exactly one quarter. Two token families are reported, a
strict one requiring a four-digit year and a permissive one admitting the publisher's
`Sep-12` form. The verdict is the same under both.

| case | verdict | segmentation-critical pass rate | peripheral fail share |
|---|---|---|---|
| CONTROL-FALSE, entries quote only "in 2019" | OVERTURNED (required) | 0.0000 | 0.6875 |
| CONTROL-TRUE-FULL, whole claim true by construction | SURVIVES (required) | 1.0000 | 0.0000 |
| CONTROL-TRUE-MINIMAL, register's literal construction | WEAKENED | 1.0000 | 0.6875 |
| REAL, `cbi_chronology.json` as retrieved | **OVERTURNED** | 0.5000 permissive, 0.0000 strict | 0.6875 |

Admissible: CONTROL-FALSE returns the required OVERTURNED and CONTROL-TRUE-FULL the
required SURVIVES. Every control prints its firing condition, per R4.1.1.

Firing conditions on the real case, both recorded, with OVERTURNED governing:

1. OVERTURNED. Two SEGMENTATION-CRITICAL entries fail the quoted-token check even under the
   permissive family: the non-bank reporting population phase-in, which fails trivially on
   an empty quotation, and **the bank to non-bank loan portfolio transfer entry at 2014Q2**.
2. WEAKENED. 11 of 16 PERIPHERAL entries fail the token check, a share of 0.6875 against the
   registered 0.30 trigger.

**A finding the register did not anticipate, and it matters for A8.4's MAY list.** The
2014Q2 transfer entry is the only place the publisher's words name a reclassification on the
`Entity Group` dimension, and its quoted sentence carries no date token at all. Its quarter
comes from the release's own reporting period, not from the quoted words. Under the strict
token family all four segmentation-critical entries fail, because the two bucket-regime
dates rest on the two-digit `Sep-12` and `Sep-19` forms. The manuscript may still say the
publisher dates a reclassification to 2014Q2, but it must attribute the quarter to the
release's reporting period rather than to the quoted sentence, or M31's own rule convicts it
of the date laundering the attack was written to catch.

Provenance condition. The chronology sha256
`44ab3cc798f0463ab2d3495a3c820f919982385e0819a2e730dd1ba36b0515e6` and every document hash
were taken in program order **before** `moa-open-data.csv` was read, and every document's
mtime precedes the chronology's, so the second overturning condition does not fire.

## 4. M30 step 2 as amended by A7, controls before the real case

The registered step 2 was vacuous: the file publishes no total row over `Entity Group` and
`Format`. A7 replaced it with two residuals over the five published `Repossessions` rows,

    R1(t) = end(t) - begin(t) - repossessed(t) - surrendered(t) + disposed(t)
    R2(t) = begin(t) - end(t-1)

at tolerance `max(5, 0.005 x (begin + repossessed + surrendered))`.

| case | verdict | R1 failing rate | R2 failing rate | R1 on undocumented dates |
|---|---|---|---|---|
| CONTROL-FALSE, hidden third book on the flow rows | OVERTURNED (required) | 0.075000 | 0.000000 | 0.107143 |
| CONTROL-TRUE, synthetic panel closing exactly | SURVIVES (required) | 0.000000 | 0.000000 | 0.000000 |
| REAL, `moa-open-data.csv` | **OVERTURNED** | 0.236559 (44 of 186) | 0.125000 (30 of 240) | 0.161905 |

Three registered conditions fire on the real file, each printed:

1. OVERTURNED. R1 fails on 0.161905 of the 105 cell-dates the chronology does not document,
   against a 0.05 trigger. Under the wider documented set that also absorbs every quarter a
   publisher-stated revision reaches back into, the undocumented rate is 0.149425.
2. OVERTURNED. R2 fails on 0.055556 of undocumented cell-dates, also above 0.05.
3. OVERTURNED. D1's positive share is 0.224299 over 107 non-zero residuals, outside
   [0.35, 0.65], and mean |R1| is 9.2903 against a median-cell tolerance of 5.0000. The
   identity is missing a term, and the missing term is an outflow: 77.6 per cent of non-zero
   residuals are negative.

The other two discriminators do not rescue it.

- D2, scale. Slope of |R1| on the opening stock is 0.00167213 with a 95 per cent interval
  of [-0.00841827, 0.01176253], which includes zero, so this condition does not fire. Fitted
  |R1| at the median opening stock of 299.5 is 9.0291.
- D3, reconstruction. **0 of the 44 failing R1 cells** are explained by the opening-stock
  restatement R2. The failure is not ordinary revision carried through.
- D4, concentration. Documented quarters fail at 0.333333 and undocumented at 0.161905 for
  R1, and 0.229167 against 0.055556 for R2. Revision does concentrate on documented
  quarters, exactly as A7 predicted, and the undocumented residue still clears the trigger
  on its own, which is why the WEAKENED escape does not apply.

Amendment effect, printed side by side as A7 requires. Under the old relative-only rule the
R1 failing rate is 0.424731, **79 of 186**, which reproduces the previous round's recorded
79 of 186 exactly. Under the A7 tolerance it is 44 of 186. The amendment halves the failing
count and the attack still overturns, so the overturn is not an artefact of an impossible
tolerance.

Robustness to the missing-row convention. Flow rows are genuinely absent from the file, not
blank, at 58 of 244 published cell-dates: `repossessed` 52 times, `surrendered` 18,
`disposed` 5. Reading absent flow rows as zero instead of dropping the cell gives 57 of 244
failing, a rate of 0.233607 against 0.236559, and a positive share of 0.241135 against
0.224299. The verdict does not turn on the convention.

Step 4 of M30, the stock against flow reading, is reported only as a byproduct of R2:
`begin(t)` equals `end(t-1)` exactly at 0.779167 of cell-dates and within tolerance at
0.875000, so the two possession rows are stocks and the three middle rows are flows. No
estimand numerator or denominator was formed. Steps 1 and 3 were not run, per A8.4.

## 5. Two data-quality observations, offered as observations and not as dates

Both are statements about the published file, which is what A7.4 authorises. **Neither may
be used to segment anything**, and neither is offered as a date. The procedure's first rule
forbids choosing a segmentation date from the data, and A8.2 bans exactly this move by name.

**The largest residual pair in the file sits on the two PDH books at the same undocumented
quarter.** At 2021Q2, Banks PDH runs `begin` 581 and `end` 302 with flows of 9 repossessed,
10 surrendered and 38 disposed, giving R1 = -260; Non-Banks PDH runs `begin` 140 and `end`
347 with flows of 1, 13 and 22, giving R1 = +215. R2 is 0.0 in both cells, so the opening
stocks were not restated. 2021Q2 appears nowhere in the chronology. Read together with A8.3,
which finds the best admissible pre segment under reading A to be 2021 to 2022, this is a
second and independent reason not to build the application inside those windows.

**Residuals are otherwise same-signed across books, not offsetting.** Across the 18 reporting
dates at which all four cells publish a complete identity and the residual is non-zero, the
median offset share is 0.000000, so the net equals the gross. The general pattern is an
unrecorded outflow common to the books, not a transfer between them, and 2021Q2 is the
exception.

Two smaller notes. The file publishes 68 distinct reporting dates, of which 67 carry
`Repossessions` rows; two are not month ends, 2025-09-01 and 2025-12-01, and 2025-12-31 does
not appear at all. And M30's confound paragraph asserts that the 2026Q1 vintage has the
Banks PDH block absent: it is not, Banks PDH publishes rows in seven categories at that
date, and what is absent for Banks PDH alone is the `Total Outstanding` category.

## 6. M32 and M33

By the coupling registered at section 6 of the register, an OVERTURNED M31 fires SPEC
section 3.3, deletes the second application, voids M32 and overturns M33 by cardinality 1.
**M32 is VOID**: no Irish panel is formed, so there is no Irish code path on which the four
controls, the tiling residual, completion or determinism could be evaluated. **M33 is
OVERTURNED at cardinality 1**: the real demonstration set contains one series, MLAR regulated
against non-regulated, returning one terminal state, UNDERPOWERED. C30 to C33 remain
withdrawn and the certification's withdrawal sweep targets stand unchanged.

## 7. Deviations from the register

1. **M31 CONTROL-TRUE.** As registered it fixes only the segmentation-critical limb. Run that
   way it returns WEAKENED, because M31 has a second PERIPHERAL limb that the retrieved
   chronology fails at 0.6875 against a 0.30 trigger. A claim-TRUE control must make the
   whole claim true, so both variants are run and printed and the admissibility gate is read
   on the full one. This is the same defect class that made M10 and M22 inadmissible last
   round, found in a control this time rather than in a result, and the ADVERSARY should
   restate M31's CONTROL-TRUE to cover both limbs.
2. **M30 CONTROL-FALSE.** The registered construction, a third unpublished book absorbing 10
   per cent of both items, is transposed onto the A7 identity: the third book takes 10 per
   cent of the three published flow rows while the two stock rows carry the full total, so
   the five published rows cannot close. The construction and its 10 per cent magnitude are
   as registered; only the test applied is the amended one, which is what A7 requires. The
   margin is thin and is reported as such: 0.075000 against a 0.05 trigger, because 10 per
   cent of a flow of about 45 accounts is close to the absolute arm of the tolerance. It was
   not retuned after the result was seen.
3. **M30 steps 1, 3 and 4 not run.** Step 2 alone is run, per A7.4, because A8.4 forbids any
   Irish estimand quantity while CONDITION A is unsatisfied.
4. **CONDITION A search coverage.** 19 of 20 on-disk documents carry a text layer, and the
   collector's 53-release search is cited rather than re-established.

## 8. What this licenses for the manuscript

The one sentence the register asked for, now standing on a reproduced search rather than on
the collector's word: on this series the segmentation dimension that can be documented, the
arrears duration buckets, is not the dimension the estimand splits on, and the dimension the
estimand splits on, `Banks` against `Non-Banks`, is the one the publisher never dates.

Two things the paper may add, both computed here. First, the publisher's five published
possession rows do not close on 44 of 186 complete cell-dates, with a systematically negative
residual the opening-stock restatement does not explain, so the deletion is supported by a
reconciliation failure as well as a documentation failure. Second, the retrieval was complete
enough to be checked: 19 of 19 quotations and 8 of 8 corroborations re-verified verbatim
against sha256-recorded files. **The paper must say the second application was attempted and
deleted on the publisher's documentation, and must not say it was not attempted.**
