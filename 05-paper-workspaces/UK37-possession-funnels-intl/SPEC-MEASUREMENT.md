# UK-37 SPEC-MEASUREMENT. Can a headline contrast in a published administrative series bear an interpretive reading?

DESIGNER specification for the rebuilt UK-37, written under
`00-strategy/ADVERSARIAL-PROTOCOL-V2.md`. Registered 2026-08-01. This file
replaces `SPEC.md` in full. It does not replace the audit trail: `SPEC.md`,
`STAGE0.md`, `RESULTS.md`, `manuscript/MANUSCRIPT.md`, the three attack
registers and the three run records remain on disk unaltered as the record of
what was tried and what failed.

Working title: Restriction Tests for Published Administrative Statistics: When
a Headline Contrast Cannot Be Read, and How to Tell.

Target ladder: Journal of Official Statistics, then International Journal of
Housing Policy, then Statistical Journal of the IAOS, then Data and Policy.
The former ladder (Journal of Financial Stability, Journal of Banking and
Finance, Journal of Housing Economics) is abandoned, because the paper no
longer asserts a finance result.

## Protocol adaptation, stated in the open

Under protocol v2 the DESIGNER sees no results. The subject matter of this
paper is a set of already-adjudicated diagnostics, so the DESIGNER was
permitted to read `attacks/v2r3_restriction.json`,
`attacks/RESTRICTION-TEST-REGISTER.md`, `attacks/V2-RESTRICTION-RUN.md`, the
three ATTACK-REGISTER files, `attacks/V2-RUN.md`, `attacks/V2-RUN-R2.md`,
`SPEC.md`, `STAGE0.md` and `RESULTS.md`, and to inspect the column and label
structure (not the values) of candidate second-series files. The DESIGNER
computed nothing. Every claim below is tagged ADJUDICATED or NEW. NEW claims
go to a blind ADVERSARY before any number exists; the DESIGNER has not seen a
number for any of them and none may be computed until its attack is
registered.

---

## 1. The question

Published administrative statistics invite comparisons. A table splits a
population into two labelled books, publishes a numerator and a denominator
for each over a long window, and a user computes the ratio of the two books'
movements. That ratio is then read as a statement about the world: this book
behaved differently from that one, and here is by how much.

Two things can stop that reading, and neither is visible in the ratio.

The first is that the labels may not have held the same population across the
window. Statistical publishers move perimeters, retire and create reporting
categories, and reclassify populations between them, and they usually say so
in a notes sheet that the ratio does not read. A comparison whose base year is
labelled under one perimeter and whose terminal year is labelled under another
is not a measurement of behaviour.

The second is that the series may not carry enough information to answer the
question after the contaminated span is removed. Administrative count flows
are driven by court listing, policy dates, firm-level operational decisions
and revision practice, and they are not Poisson around a trend. Removing the
contaminated span shortens the record and widens every interval, and the user
who restricts honestly can end up with an interval so wide that it separates
nothing. There is no standard practice that returns that answer. Standard
practice returns a number.

The question this paper asks is therefore procedural, not substantive:

> Given a published administrative series, a headline contrast computed from
> it, and the publisher's own documentation of changes to that series, can a
> user decide, before interpreting, whether the contrast can bear an
> interpretive reading at all; and what does that decision procedure return on
> real published series?

The paper is a measurement paper. It reports a large and striking published
contrast together with the disciplined reasons it cannot be read as it
appears, and it generalises the reasoning into a procedure other users can
run.

## 2. The estimands

There are two, at two levels, and confusing them is the single most likely way
this paper goes wrong.

### 2.1 Object-level estimand, per series

For a published series with two labelled books b in {R, N}, a count numerator
P and a count denominator A at annual grain:

    I_b,y   = P_b,y / A_b,y
    C_b(y0, y1) = I_b,y0 / I_b,y1
    rho(y0, y1) = C_R(y0, y1) / C_N(y0, y1)
                = [I_R,y0 I_N,y1] / [I_R,y1 I_N,y0]

rho(base, T) is the quantity the published table asserts when a user compares
the two books over the full window. It is the object of the diagnostic, not
the object of the paper. This paper does not claim a value for it on any
series. It claims things about whether a value for it can be claimed.

### 2.2 Paper-level estimand, the procedure's verdict

Let D be the restriction procedure of section 5. D takes as input: the
published panel; the publisher's own documentation of dated changes; a
verdict scale with two thresholds; and three power floors. D returns exactly
one element of

    {SURVIVES, WEAKENED, COLLAPSES, UNDERPOWERED, UNDECIDABLE}

together with the segment statistics, the excised bridge, the tiling residual,
the dispersion estimate, the floors and the reason for the verdict. The
paper's estimand is the verdict function D itself: what it returns, why, on
which real series, and whether its four positive controls demonstrate it
capable of returning each verdict when that verdict is the truth.

UNDERPOWERED and UNDECIDABLE are terminal outcomes, not failures to reach a
result. They are the outputs the procedure exists to produce, and the paper's
central methodological claim is that a procedure without them is not honest
about published administrative data.

### 2.3 Derived quantities the procedure reports

    rho_pre, rho_post   the label-stable segment contrasts
    rho_bridge          the excised span containing the documented move
    rho_full            the straddling contrast the published table asserts
    delta_clean         [ln rho_pre + ln rho_post] / (L_pre + L_post)
    k                   S / (L_pre + L_post), S the full span in years
    rho_stable          exp(k [ln rho_pre + ln rho_post])
    phi                 quasi-Poisson overdispersion of the count numerator
    phi_max             the largest phi the observed cell counts can carry and
                        still meet the width floor
    H = phi_max / phi   the DISPERSION HEADROOM. H >= 1 means the series can
                        support an interval narrow enough to decide; H < 1
                        means it cannot, whatever the point estimate is
    MDE80               exp(2.802 SE), the smallest true rho detected at
                        80 per cent power against a null of 1.00

H is new in this specification and is the cheapest transportable primitive the
paper offers: it needs only the published count series and the width the
decision requires, and no documentation, no segmentation and no second book.
Its value on MLAR is an arithmetic consequence of numbers already adjudicated;
its value on any other series is NEW.

---

## 3. THE CENTRAL DESIGN DECISION

### 3.1 The decision

**(a). The paper generalises the diagnostic and demonstrates it on MLAR plus a
second published series, with a cheap screening statistic run over a wider
panel of published series that are already on disk.**

The demonstration ladder, in decreasing cost and increasing breadth:

1. **MLAR, full application, already done and adjudicated.** The regulated
   versus non-regulated possession contrast; verdict UNDERPOWERED at the width
   floor; four positive controls passed. This is the anchor and no part of it
   needs recomputing.
2. **One second series, full application, NEW and expensive.** Named in
   section 3.4: the Central Bank of Ireland Residential Mortgage Arrears and
   Repossessions Statistics, Banks against Non-Banks. A different publisher, a
   different country, a different kind of documented move (portfolio transfer
   rather than statutory perimeter change), and a different candidate failure
   mode (a pre segment that may not exist at all, which returns UNDECIDABLE
   rather than UNDERPOWERED).
3. **A screening panel, cheap, NEW.** The dispersion headroom H computed on
   every published possession or foreclosure count series already on disk in
   this workspace and in UK-16, with no documentation work and no
   segmentation. Its only purpose is to establish whether MLAR's H is exotic
   or typical.

### 3.2 Why (a) and not (b)

Five reasons, in order of weight.

**One. On MLAR alone the paper has no positive demonstration.** The MLAR
application returned UNDERPOWERED. A procedure demonstrated once, returning
its null-of-nulls, is indistinguishable from an elaborate way of declining to
answer. The four synthetic positive controls show the procedure can return
COLLAPSES, SURVIVES and UNDERPOWERED on constructed data, which is exactly
what protocol v2 section 2 demands of an attack; they do not show it returns
different verdicts on different real series. A second real application is to
the paper what a positive control is to an attack, and this programme's own
protocol is the argument for requiring it.

**Two. The Journal of Official Statistics is a journal about procedures.** Its
subject is how official statistics are produced, documented and used. A
critique of one FCA table is a note for a supervisory bulletin. A restriction
procedure with a stated verdict scale, stated power floors, a documentation-
first segmentation rule, positive controls and two real applications is a
methods paper. The difference between the two is almost entirely the second
application.

**Three. The novel content is the power floor, and the power floor is the part
that most needs to be shown biting differently.** Break tests, robustness
grids and specification curves all return numbers. What this procedure adds is
a floor that converts a thin restricted window into UNDERPOWERED instead of
into a favourable point estimate. On MLAR the floor binds on dispersion and
not on counts, which is a specific and slightly surprising failure mode: every
one of the eight adjudicating cells carries thousands of possessions and the
event floor passes by a factor of 119, yet the width floor fails by a factor
of 5.166 on MDE, which is MDE80 of 9.046915 against the 1.7514 the floor
implies. Whether that is a property of MLAR or a property of
published administrative count series generally is exactly the question a
second series and a screening panel answer, and it is the question a referee
will ask first.

**Four. The reusable artefact needs at least two calls to be credible as an
artefact.** The released deliverable is a procedure, not a finding. A
procedure that has only ever been run on the panel it was written for is a
script. Running it on a panel assembled by a different publisher, with
different row labels, a different periodicity convention and a different
documentation format, is the minimum evidence that its interface is a general
one.

**Five. The marginal cost is genuinely lower than the first application.** The
four positive controls are series-agnostic: A, B, C1 and C2 are synthetic
panels built inside the procedure and reused unchanged. The verdict scale, the
power floors, the multiplicative decomposition check and the inference machinery
all transfer.
What does not transfer, and is the whole cost, is the documentation work and a
fresh blind adversarial cycle.

### 3.3 What would make me choose (b) instead, registered now

The fallback is registered in advance so it cannot be renegotiated once the
second series is inconvenient.

The paper falls back to (b), a single-series measurement critique with the
screening panel retained, if either of these holds at G1:

- **Documentation failure.** The dates of the second series' reclassification
  events cannot be established from the publisher's own published
  documentation to a quarter. The procedure's first rule is that segmentation
  comes from documentation and never from a break search. If a series' moves
  cannot be dated from documentation, the procedure does not apply to it, and
  applying it anyway by using a data-driven break date would destroy the
  paper's central methodological commitment to buy a second application.
- **Panel failure.** The second series does not admit the estimand at all,
  because a numerator or a denominator is not published by book, or the two
  books cannot be reconciled to a published total.

In either case the second application is deleted rather than weakened, its
deletion and its reason are reported in the paper, and the paper says that a
second full application was attempted and why it could not be made. Under (b)
the screening panel still runs, because it needs no documentation.

A second application that RETURNS UNDERPOWERED is not a reason to fall back.
It is a result, and a rather strong one: it would say that the failure is not
a property of the FCA return.

### 3.4 Inventory of candidate second series, and what each would cost

Everything below is already on disk. No item requires a registration, a login
or a wall.

| candidate | file | shape | documented move available | fitness |
|---|---|---|---|---|
| **Ireland, CBI arrears and repossessions** | `data/raw/moa-open-data.csv`, 19,199 rows, 68 reporting dates, 46 row labels, Entity Group in {Banks, Non-Banks}, Format in {PDH, BTL}, categories including Arrears, Repossessions, Legal Status, Duration in Legal Proceedings | numerator: repossessions on foot of an order, voluntarily surrendered, disposed. denominator: arrears accounts by duration bucket. two-book split: Banks against Non-Banks, and separately PDH against BTL | yes, several: the non-bank reporting population phases in over 2009Q3 to 2012Q1; the arrears duration buckets change twice, over-180 days for 2009Q3 to 2012Q2, over-720 days for 2012Q3 to 2019Q2, and finer buckets from 2019Q3; and loan portfolio transfers from banks to non-bank entities move populations between the two books | **CHOSEN.** The closest structural analogue to MLAR that is not MLAR: same estimand shape, two labelled books, a count numerator over a count denominator, a documented move that transfers a population between books for reasons unrelated to the behaviour being measured |
| Spain, CGPJ evictions by originating procedure | `data/raw/cgpj_series_crisis_tsj_2026T1.xlsx` | lanzamientos practicados split by originating procedure from 2013T1; ejecuciones hipotecarias presentadas from 2007T1 | the split itself begins in 2013T1, so the label is born mid-window | rejected as the second full application. A label born mid-window is the UK-39 pathology, not this one, and running it here would duplicate UK-39 rather than extend UK-37. Retained for the screening panel |
| Spain, INE foreclosure certificates | `data/raw/ine_eh_*.csv` | quarterly from 2014T1 | series starts at the definitional break | same objection; window too short for a pre and a post segment. Retained for the screening panel |
| England and Wales, MoJ possession actions | UK-16 `data/raw/mortgage-landlord-possession-csvs-2026-q1.zip`, quarterly 1999 to 2026Q1, 218 courts, full funnel | claims, orders, warrants, repossessions, mortgage separable | the 2020 to 2021 stay is a suppression, not a perimeter move; recording changes exist but no book-to-book reclassification | rejected as second full application: there are not two labelled books whose perimeter moves. Retained for the screening panel, where it is the longest and largest count series available |
| United States, FHFA foreclosure prevention report | `data/raw/fhfa_fpr_1q2026.pdf`, extracted to `data/processed/fhfa_1q2026_tables.csv` | 17 quarters, 2022Q1 to 2026Q1 | none dated in the extracted range | rejected. Seventeen quarters cannot carry a pre segment, a bridge and a post segment |
| United States, Freddie Mac loan-level | shared `freddie_sample_parts` | loan level, not a published aggregate table | field births, which is UK-39's object | rejected. The paper is about published aggregate tables, which is what its users read |

**What the second application would actually cost.**

1. *One open download and a manifest entry.* The CBI open CSV is already on
   disk, but the CBI's own dating of the bank to non-bank transfers and of the
   bucket redefinitions lives in the quarterly Residential Mortgage Arrears
   and Repossessions Statistics commentary, which is published as open PDF and
   is not in the workspace. Estimated tens of megabytes, no wall. If a
   quarter-level date cannot be read out of it, section 3.3 fires.
2. *A data-dictionary pass before the ADVERSARY writes.* Protocol v2 gives the
   ADVERSARY the SPEC and the data dictionary and nothing else. G1 must
   therefore produce a CBI dictionary containing row labels, entity groups,
   formats, category names, date coverage, cell-presence counts and the
   transcribed documentation chronology, and containing no rate, no ratio and
   no aggregate that could be read as a result.
3. *A full blind adversarial cycle.* A new register on the second series, an
   ANALYST run, an ADJUDICATOR reading. The four positive controls transfer
   unchanged; the windows, the documentation chronology, the integrity branch
   and the floors must be registered afresh because they are series-specific.
   On this workspace's own record, the MLAR restriction cycle was one register
   plus one run plus one adjudication; the second should be comparable, since
   the machinery exists.
4. *One genuine risk, priced.* The CBI Banks against Non-Banks contrast may
   have no admissible pre segment at all, because the non-bank reporting
   population phases in from 2009Q3 to 2012Q1 and the first documented bucket
   regime ends 2012Q2. If so the procedure returns UNDECIDABLE, which is a
   fifth terminal state that MLAR never exercised. That is a good outcome for
   a methods paper and a poor one for anyone hoping for a substantive Irish
   result. The paper must be written so that it does not need one.

**What the screening panel costs.** Close to nothing. H requires the published
count series, a quasi-Poisson fit and the width the decision needs. No
documentation, no segmentation, no two-book structure, no new downloads. It
runs on MLAR (two books), MoJ England and Wales (mortgage possession claims,
orders, warrants and repossessions), CBI Ireland (repossessions on foot of an
order, and voluntary surrenders), CGPJ Spain (ejecuciones presentadas and
lanzamientos) and INE Spain (ejecuciones iniciadas).

### 3.5 Position against the neighbouring in-programme paper

UK-39 asks how often statistically detected breaks in administrative data
coincide with the data's own schema history, across six registers, and its
object is the break detector. This paper asks whether a headline contrast in a
published aggregate table can bear an interpretive reading after the
documented moves are removed, and its object is the interpretive comparison
and its power. The two differ on three axes and the manuscript must say so
explicitly in section 2: UK-39 works on microdata registers, this on published
aggregate tables; UK-39's segmentation comes from a break detector and is
compared against schema events, this specification forbids a data-driven break
search from ever moving a window; and UK-39 has no power floor, while the
power floor is this paper's central contribution. A referee who has read both
must be able to state the difference from this paper's section 2 alone.

---

## 4. Data and provenance

All series are open, retrieved by direct download, no registration, no login,
no wall. Full byte counts and sha256 digests are in `data/raw/MANIFEST.md` and
in UK-16's `DATA-MANIFEST.md`.

| role | source | licence | coverage | on disk |
|---|---|---|---|---|
| primary application | FCA and Bank of England, Mortgage Lenders and Administrators Return, detailed long-run tables, sheet 1.7 sections A and B, items 5 and 29, plus the Notes sheet and the per-sheet note rows | reuse with attribution | quarterly 2007Q1 to 2026Q1; 2009 to 2025 used | UK-16 `data/raw/mlar-statistics-detailed-long-run.xlsx`, sha256 `b0afc4d91697632cb05ebf8458e303d828dc5214679cf7c5358270de036e7a6d` |
| second application (NEW) | Central Bank of Ireland, Residential Mortgage Arrears and Repossessions Statistics, open CSV, plus the quarterly commentary for the documentation chronology | CC BY 4.0 | quarterly 2009Q3 to 2026Q1, 68 reporting dates | `data/raw/moa-open-data.csv`; commentary PDFs to be retrieved at G1 |
| screening panel (NEW) | MoJ Mortgage and Landlord Possession Statistics court CSVs | OGL v3 | quarterly 1999 to 2026Q1 | UK-16 `data/raw/mortgage-landlord-possession-csvs-2026-q1.zip` |
| screening panel (NEW) | CGPJ series on the effect of the crisis, by TSJ | public reuse with attribution | 2007T1 to 2026T1 filings; 2013T1 to 2026T1 evictions by procedure | `data/raw/cgpj_series_crisis_tsj_2026T1.xlsx` |
| screening panel (NEW) | INE Estadistica sobre Ejecuciones Hipotecarias | INE open data | 2014T1 to 2026T1 | `data/raw/ine_eh_24468.csv`, `ine_eh_7709.csv`, `ine_eh_7711.csv` |

The panel used by the adjudicated MLAR arm is assembled by
`code/v2r2/r2common.py mlar_panel()` and is not re-derived. The regulated book
is sheet 1.7 section A, the non-regulated book section B, the numerator is
item 29 new possessions in the quarter summed over four quarters, and the
denominator is item 5 accounts in arrears of at least 1.5 per cent of balance
on the four-quarter mean.

House rules, all inherited and all binding: public data only; every number from
Python on the shared venv at
`05-paper-workspaces/_shared-credit-data/.venv/bin/python`; SEED=0;
deterministic; no package installs; real computed numbers only and never an
illustrative one; British spelling; zero em dashes; counts printed beside every
ratio; no git operations by any agent.

---

## 5. The procedure, stated so it can be attacked

D is the generalisation of the restriction test at
`attacks/RESTRICTION-TEST-REGISTER.md`. Six steps.

1. **Documentation first.** Enumerate every dated change to the series from
   the publisher's own documentation, programmatically where the documentation
   is machine-readable. A data-driven break search may be reported and may
   downgrade a verdict; it may never relocate a window and may never upgrade a
   verdict.
2. **Segment.** Fix a pre segment and a post segment whose endpoints are
   labelled under the same perimeter, with a buffer after the last plausible
   relabelling date long enough for the publication's own pipeline lag. Excise
   the bridge. No endpoint year may be a suppression year.
3. **Compute and check the multiplicative decomposition.** rho_full must equal
   rho_pre x rho_bridge x rho_post to a log residual below 1e-9. A larger
   residual means the panel was not held fixed and the run is void. This is a
   run-validity gate and never a finding; the name was changed at round four
   when the claim form was struck, and the change is recorded at section 7,
   D-Group 5, entry D27.
4. **Carry the clean evidence across the claimed span.** rho_stable =
   exp(k [ln rho_pre + ln rho_post]), with k = S / (L_pre + L_post). This
   neither credits nor debits the excised bridge.
5. **Power floors, evaluated BEFORE any interpretation.** An event floor on
   every adjudicating numerator cell; a denominator floor on every
   adjudicating denominator cell; and a width floor, SE(ln rho_stable) at or
   below the width the decision requires. Estimate the overdispersion phi from
   the series and never assume it. If the primary variant fails any floor the
   verdict is UNDERPOWERED and the run stops, with one exception in one
   direction: an informative non-primary variant returning COLLAPSES still
   forces COLLAPSES.
6. **Ladder, read off the lower bound, with downgrade-only conditions.**
   Verdict from the 95 per cent lower bound against the two thresholds;
   conditions that can only downgrade; then print everything, including every
   variant that was computed and the mechanical band each uninformative
   interval would have carried, in the machine-readable object and not in the
   prose, so that it cannot be quoted as a result.

Admissibility: D is inadmissible on any series until control A returns
COLLAPSES, control B returns SURVIVES, and controls C1 and C2 return
UNDERPOWERED, each through the same code path with nothing changed.

---

## 6. NUMBERED CLAIM LIST

Each claim is one falsifiable sentence, the statistic it rests on, and a tag.
ADJUDICATED means the number exists and has been through the registered
adversarial chain; the source file is named. NEW means no number exists, the
DESIGNER has not seen one, and the claim must be registered by a blind
ADVERSARY with a numeric falsification condition and a positive control before
the ANALYST may compute it.

### Part A. What the published table asserts

**C1.** The FCA MLAR published series asserts a regulated versus non-regulated
compression contrast of rho_full = 5.6965 over 2009 to 2025, computed as the
ratio of the two books' compression factors on possessions per arrears case.
*Statistic:* rho_full = 5.696531, cross-checked against the headline
pipeline's own Q(2025) = 5.697. *Tag:* ADJUDICATED
(`attacks/v2r3_restriction.json`, `cross_checks`).

**C2.** That contrast is asserted on eight cells that are individually large,
not on thin data: the eight adjudicating possession cells carry between 2,973
and 36,978 possessions and the eight arrears cells between 39,077 and 217,796
cases. *Statistic:* the cell table in `real.variants.V1.cells`. *Tag:*
ADJUDICATED.

**C3.** The two label-stable segments either side of the documented move each
assert a contrast less than half the size of the straddling one: rho_pre =
1.6875 over 2009 to 2015 and rho_post = 1.6845 over 2018 to 2025, against
rho_full = 5.6965. *Statistic:* rho_pre = 1.687458, rho_post = 1.684499.
*Tag:* ADJUDICATED.

**C4.** STRUCK at round three. M4 returned OVERTURNED and the certification
dropped C4 from the claim list entirely rather than weakening it. Demoted to
section 7, D-Group 5, entry D27, where the claim text and its sweep targets are
recorded. The multiplicative decomposition survives ONLY as the procedure's own
run-validity gate at section 5 step 3, never as a finding.

### Part B. What the publisher's own documentation says

**C5.** The workbook's own Notes sheet dates the second-charge reclassification
to 2016Q1, one quarter earlier than the statutory Mortgage Credit Directive
implementation date of 21 March 2016 would imply, stating that most second
charge loans sat in a separate non-regulated reporting category up to 2015Q4
and are included in the regulated section from 2016Q1. *Statistic:* the two
Notes rows enumerated at `mlar_note_changes`. *Tag:* ADJUDICATED.

**C6.** Nine distinct dated reporting-instruction statements are enumerable
programmatically from the workbook's own note rows, of which two fall on the
headline sheet or inside an endpoint year. *Statistic:* `mlar_note_changes`,
nine entries across sheets 1.11, 1.21, 1.32, 1.33, 1.6, 1.7 and Notes;
`mlar_note_landing.material`, two entries. *Tag:* ADJUDICATED.

**C7.** A second documented reporting change sits inside the terminal endpoint
year of the headline comparison: sheet 1.7 carries a 2025Q2 note that some
arrears cases were reclassified as possessions, increasing the stock, with the
increase not fully reflected in the new possessions number because it is a
correction. *Statistic:* the sheet 1.7 note row at 2025Q2. *Tag:* ADJUDICATED.

**C8.** STRUCK at round three. M8 returned OVERTURNED. Demoted to section 7,
D-Group 5, entry D28, where the claim text and its sweep targets are recorded.
The differential level shift at the documented date may not be reported as a
finding, at either candidate date, at any precision.

**C9.** The two candidate label moves inside the primary pre segment do not
reach the same threshold, so the pre segment is not declared contaminated:
-0.2452 [-0.4845, -0.0060] at 2014Q2 and -0.2774 [-0.5214, -0.0335] at 2015Q2,
neither exceeding 0.35. *Statistic:* the integrity branch,
`real.integrity_branch.fires` = false. *Tag:* ADJUDICATED.

**C10.** The population that moves at the documented date is a large fraction
of the denominator the contrast is computed on: 13.7 per cent of the regulated
arrears denominator arrives in the single move quarter, the regulated book
gaining 20,415 cases (+15.9 per cent) against the mean of the four preceding
quarters while the non-regulated book loses 9,749 (-13.6 per cent).
*Statistic:* `perimeter_jump_2016Q2`, descriptive by registration. *Tag:*
ADJUDICATED.

### Part C. What the restriction procedure returns on MLAR

**C11.** Excising the label-unstable bridge leaves a bridge contrast that is
itself undecided: rho_bridge = 2.0040 with a 95 per cent interval of
[0.733, 5.481], which spans 1.00. *Statistic:* `rho_bridge` = 2.004041,
`rho_bridge_ci95`. *Tag:* ADJUDICATED.

**C12.** The restricted statistic cannot be reported, because the primary
variant fails the width floor: SE(ln rho_stable) = 0.7860 against a floor of
0.20, giving an interval of [0.775, 16.884], an upper-to-lower bound ratio of
21.78 against a permitted 2.20, and MDE80 = 9.047 against the 1.751 the floor
implies. *Statistic:* `power_check.width_floor`. *Tag:* ADJUDICATED. Restated
2026-08-02: the point estimate the interval sits on is struck at section 7,
D-Group 5, entry D30, and may not be named here or anywhere. The claim's status
is unchanged, M12 SURVIVES; only the struck token is removed.

**C13.** The failure is not a small-numbers problem: the event floor passes by
a factor of 119 and the denominator floor by a factor of 78, and the sum of
inverse possession counts over the eight cells is 0.0014564, which at phi = 1
would give SE = 0.047, comfortably inside the floor. *Statistic:*
`power_check.event_floor`, `denominator_floor`, `sum_inverse_P_8cells`. *Tag:*
ADJUDICATED.

**C14.** The failure is entirely dispersion: the estimated quasi-Poisson
overdispersion of the quarterly possession series is 280.05 under the primary
specification and 292.77 under the register's literal one, against the 18.13
that the observed cell counts can carry and still meet the width floor.
*Statistic:* `phi.used` = 280.05281; `max_phi_the_floor_allows_at_these_counts`
= 18.132. *Tag:* ADJUDICATED.

**C15.** The dispersion is not a pandemic artefact: it is 152.79 in the
2009Q1 to 2015Q4 pre segment, which contains no pandemic quarter, and 60.80 in
the post segment with 2020 and 2021 removed, both above the 18.13 the floor
allows. *Statistic:* `power_check.phi_subwindow_diagnostics`. *Tag:*
ADJUDICATED.

**C16.** No registered variant rescues the comparison: all four fail the width
floor, with SE of 0.7860, 0.8527, 0.8273 and 0.7860 and MDE80 of 9.05, 10.91,
10.16 and 9.05, so the single registered exception, an informative non-primary
variant returning COLLAPSES, does not arise. *Statistic:* `real.variants` V1 to
V4. *Tag:* ADJUDICATED.

**C17.** The adjudicated verdict on MLAR is UNDERPOWERED at step 1 of the
registered decision rule, on the width floor, under both dispersion
specifications. *Statistic:* `final_verdict.verdict` = UNDERPOWERED, step 1.
*Tag:* ADJUDICATED.

### Part D. What the procedure is demonstrably capable of

**C18.** The procedure is capable of returning COLLAPSES when the contrast is
false by construction: on a synthetic panel where every intensity is constant
so the true contrast is 1.000 at every date and the only event is a
low-intensity segment moving between books, the straddling comparison returns
rho_full = 2.9767, inside the range the original specification claimed, while
the restriction test returns rho_stable = 1.0623 with an interval of
[0.8976, 1.2572] and the verdict COLLAPSES. *Statistic:* control A. *Tag:*
ADJUDICATED.

**C19.** The procedure is capable of returning SURVIVES when the contrast is
true by construction: on the identical panel with a genuine threefold
regulated compression laid underneath, it discards the relabelling inflation
of rho_full = 7.9838 and returns rho_stable = 3.0278 with [2.5256, 3.6298] and
the verdict SURVIVES. *Statistic:* control B. *Tag:* ADJUDICATED.

**C20.** The power floor is capable of overriding a favourable truth: on two
thinned constructions whose true rho_stable is 2.775 and whose point estimates
land near 2.8, the procedure returns UNDERPOWERED rather than SURVIVES, naming
the width floor in one case and the event floor in the other. *Statistic:*
controls C1 (SE 0.2758) and C2 (minimum cell 20 possessions). *Tag:*
ADJUDICATED.

**C21.** STRUCK at round three. M21 returned OVERTURNED. Demoted to section 7,
D-Group 5, entry D29, where the claim text and its sweep targets are recorded.
Control A's own headline of 2.9767 on a panel whose true contrast is 1.000 at
every date remains quotable as a recorded control result, always labelled
synthetic; what is struck is the comparison of that figure against the disclosed
prior range, which is recorded at D29 and nowhere else.

### Part E. What is and is not licensed on MLAR

**C22.** NARROWED at round four; the round-three wording is STRUCK. The
restricted point estimate may not be named at all, so the claim may no longer be
stated as a refusal to report a specific value. Demoted to section 7, D-Group 5,
entry D30. The certified round-four replacement, M22 SURVIVES, is that the
governing interval on the stable contrast has an upper-to-lower bound ratio above
2.20 under every dispersion choice the register enumerates, at 21.78435,
517.33873, 3.03622 and 3.78687, so it cannot separate the ladder's thresholds of
1.50 and 2.20. *Statistic:* `results/measurement_final.json`, attacks M22.
*Tag:* ADJUDICATED (`attacks/CERTIFICATION-REPAIR-ROUND.md`, C22 narrowed).

**C23.** Withdrawing the contrast as a measurement artefact is equally not
licensed: the registered three-part reclassification finding did not fire,
because condition (iii) fails, rho_bridge = 2.0040 but its interval includes
1.00, and because both label-stable segments carry point contrasts of 1.6875
and 1.6845 that are inconsistent with the whole contrast living in the bridge.
*Statistic:* `reclassification_finding.label` =
NONE_OF_THE_THREE_REGISTERED_LABELS. *Tag:* ADJUDICATED.

**C24.** The single sentence the MLAR evidence licenses is that on public MLAR
data the England and Wales regulated versus non-regulated compression contrast
cannot be separated from the documented 2016 perimeter move. *Statistic:* the
conjunction of C17, C22 and C23. *Tag:* ADJUDICATED.

**C25.** DROPPED at round four under its own registered drop condition, not
merely untested: no rung of the planted-shift ladder clears the registered null
p99. Demoted to section 7, D-Group 5, entry D31, where the claim text, the
firing counts and the selected quarter are recorded. What is due instead is the
registered MANDATORY statement: the scan's detection floor lies above the break
it selected, since the smallest planted shift the ladder tests, 0.5 log points,
exceeds the observed maximum absolute difference of 0.41044, so the break the
scan selected may not be used at M28 or anywhere else. *Statistic:*
`results/measurement_final.json`, repairs_applied entry 5. *Tag:* ADJUDICATED
(`attacks/CERTIFICATION-REPAIR-ROUND.md`, M25 DROPPED).

### Part F. The generalised procedure (NEW)

**C26.** The restriction procedure of section 5 can be stated
series-independently, taking as its only series-specific inputs the panel, the
publisher's documentation chronology, the two ladder thresholds and the three
floors, and it returns exactly one of five terminal states. *Statistic:* the
released implementation runs unchanged on at least two panels assembled by
different publishers with different row grammars, with the four positive
controls passing on each. *Tag:* NEW.

**C27.** The dispersion headroom H = phi_max / phi is computable from a
published count series alone and correctly predicts, without any segmentation
or documentation, whether the restriction test's width floor will fail on that
series. *Statistic:* H on MLAR equals 18.132 / 280.05, and the predicted and
realised width-floor outcomes agree on every series in the demonstration set.
*Tag:* NEW. Note for the ADVERSARY: H on MLAR is an arithmetic consequence of
adjudicated numbers, but the claim that H PREDICTS the floor outcome on other
series is not, and it is the falsifiable part.

**C28.** STRUCK at round three and again at round four. M28 returned OVERTURNED,
and M25's drop then removed the break this claim compares the documentation
against, so the comparison has no second term. Demoted to section 7, D-Group 5,
entry D32, where the claim text and its sweep targets are recorded.

**C29.** The width floor, and not the event floor or the denominator floor, is
the binding constraint on published administrative count comparisons: across
the demonstration and screening sets, the event and denominator floors pass
where the width floor fails, and no series fails the event floor while passing
the width floor. *Statistic:* per-series floor outcomes across the screening
panel. *Tag:* NEW.

### Part G. The second full application (NEW)

**C30.** The Central Bank of Ireland arrears and repossessions series admits
the same estimand as MLAR, with two labelled books whose composition is
changed by documented events unrelated to the behaviour being measured.
*Statistic:* the assembled two-book panel with numerator, denominator and
reconciliation to the published totals. *Tag:* NEW.

**C31.** The publisher's own documentation dates the moves that contaminate
that contrast to a quarter, without any break search. *Statistic:* the
transcribed chronology, one dated entry per event, each carrying a page-level
provenance reference to a Central Bank of Ireland publication. *Tag:* NEW.
If this claim fails, section 3.3 fires and the second application is deleted.

**C32.** STRUCK at round four. M32 is VOID, recorded by the section 6 coupling
on M30 and not computed, because M30 step 2 overturned the admissibility of the
estimand on that publisher's own rows. Demoted to section 7, D-Group 5, entry
D33. No contrast, verdict, segment, bridge, dispersion, floor outcome or terminal
state for that series may be reported anywhere.

**C33.** At least one series in the demonstration set exercises a terminal
state that MLAR does not, so the procedure is shown to discriminate between
published series rather than to reject all of them. *Statistic:* the set of
distinct terminal states returned across the demonstration set. *Tag:* NEW.
This is the claim most likely to fail, and it must be reported as failed
rather than engineered around if it does.

### Part H. The screening panel (NEW)

**C34.** STRUCK at round four as a dispersion claim. M34 returned OVERTURNED and
only the count form survives. Demoted to section 7, D-Group 5, entry D34, where
the claim text and its sweep targets are recorded. The certified replacement is
a bare count and nothing more: 245 of 245 computed published series fail the
width floor, with 222 of them unable to pass at any dispersion, the complement
being the 23 with the arithmetic capacity to pass. No generality claim about
published statistics, and no statement about what interval-based readings of
them are, is licensed by that count. *Statistic:* the M34 panel rows in
`results/measurement_final.json`. *Tag:* ADJUDICATED as a count only
(`attacks/CERTIFICATION-REPAIR-ROUND.md`, part three).

**C35.** MLAR's dispersion is not an outlier within that panel. *Statistic:*
MLAR's phi and H against the panel's distribution, with the rank reported.
*Tag:* NEW. This is a two-sided claim: if MLAR is an outlier, that is reported
and the paper's generality claim is weakened accordingly.

### Part I. Reflexive claims about the certification chain itself (NEW)

**C36.** STRUCK at round three. M36 returned OVERTURNED. Demoted to section 7,
D-Group 5, entry D35, where the claim text and its sweep targets are recorded.
The paper leans on R2-A3 for nothing, so nothing downstream depends on the
consequence this claim asked to have adjudicated.

**C37.** A positive control can be registered with the confound running in the
wrong direction and still be recorded as passing: R2-A3's literal claim-FALSE
control returns a straddling headline of 0.6781 rather than the apparent
confirmation its register claimed, and its added mirror returns 1.7981, while
the restriction test's own control A, built in the documentarily correct
direction, returns 2.9767. *Statistic:* the three recorded control headlines.
*Tag:* ADJUDICATED as recorded facts; the general claim that control direction
is a distinct and checkable failure mode of adversarial protocols is NEW.

---

## 7. WHAT IS DROPPED, claim by claim

The list below is the target list for the repository-wide withdrawal sweep
required by protocol v2. A claim is dropped when it must not appear in the new
manuscript, the new results file, the new response to reviewers, the abstract,
any figure, any caption or any appendix, in any form, including as an
illustration, a motivating example or a weakened version of itself.

### D-Group 1. The four-jurisdiction comparison, withdrawn in full at round one

| id | dropped claim | why | sweep targets |
|---|---|---|---|
| **D1** | The England and Wales against Ireland matched-severity dispossession comparison, at every perimeter pairing, in every year, at every convention and at every matched-severity cell | A1, A2 and A3 all returned OVERTURNED | "matched severity", "P_stock", "P_flow", the per-year P and G tables, 13.97, 8.01, 4.56, 1.141 |
| **D2** | The predicted conduct-regulation ordering Ireland > UK regulated >= Spain > US judicial > US non-judicial | the comparison it ordered is withdrawn | the ordering sentence in any form |
| **D3** | The least-favourable-cut statements attached to the cross-country comparison, at every scope | withdrawn with it, and in any case computed over a hand-written candidate space | min-over-grid P and G tables, 2.182, 0.049, 12.238, 1.021 |
| **D4** | The composition-null bound that tested the cross-country ratio, and its per-year verdicts | it bounded a withdrawn ratio | `results/attack_composition_bound.json` figures |
| **D5** | The Irish funnel-stage description: proceedings, orders and completions per 1,000 accounts | it existed only to interpret the withdrawn gap | the Irish funnel table, `results/ie_orders.json` figures |
| **D6** | The Irish court-list, orders-granted and repossession-reconciliation findings | support for the withdrawn arm | `results/cbi_reconciliation.json` figures |
| **D7** | The Spanish flows panel and every Spanish institutional-event reading (RDL 6/2012, RDL 27/2012, Ley 1/2013, Aziz) | support for the withdrawn arm | lanzamientos and ejecuciones counts, the Spanish event list |
| **D8** | The whole-Enterprise FHFA benchmark | it located the withdrawn comparison against a United States population | `results/fhfa_extract.json` figures |
| **D9** | The severity crosswalk as a *finding*, including its sensitivity bounds | it existed to make the withdrawn comparison possible | crosswalk cells (0.04, 20), (0.02, 10), 2.48, 4.13 |

Note on D7 and D9: the Spanish series and the crosswalk may reappear in the
new paper ONLY as inputs to the screening panel or as inventory in section
3.4, never as findings about enforcement, and the sweep must distinguish those
two uses rather than deleting the file names.

### D-Group 2. The United States arm, withdrawn or superseded

| id | dropped claim | why | sweep targets |
|---|---|---|---|
| **D10** | The United States level contrast, the difference in eventual probability of forced sale between judicial and non-judicial states | A4: the sign flips between competing-risk extremes in a quarter of entry years and the pooled difference sits inside the permutation null at p = 0.083 | 0.3087, 0.3634, -5.48 points, -9.66 points |
| **D11** | The United States duration contrast as a retained secondary finding | it was retained under the abandoned finance framing; the new paper is not about enforcement outcomes and has no place for it | 1.727, 1.909, 1.225, 125 against 102 months, 21 against 11 months |
| **D12** | The 40th-percentile time-to-completion statistic | Methods-versus-code mismatch: the code selects the quantile adaptively | "40th percentile" |
| **D13** | The description of United States duration as running from 180-day entry | corrected at the previous rebuild to the first credit-event month | "from 180 days past due" as a duration origin |
| **D14** | Every claim resting on the Freddie loan-level sample | the new paper is about published aggregate tables; loan-level microdata is UK-39's and UK-M4's object | 181,514, 145,112, 5,350,000, `freddie_sample_parts` as an input to a finding |

### D-Group 3. The within-country finance claim, superseded at round two and round three

| id | dropped claim | why | sweep targets |
|---|---|---|---|
| **D15** | That the FCA-regulated book's possession rate per arrears case fell 6.64-fold between 2009 and 2024 while the non-regulated book's did not fall, read as a statement about conduct regulation | R2-A3 overturned the interpretive reading; the restriction test then returned UNDERPOWERED | 6.637-fold, 169.78, 25.58, 93.85, 108.53 |
| **D16** | The compression ratio Q(2024) = 7.674 [7.313, 8.059], and the whole per-year Q series read as a conduct effect | same | 7.674, 7.313, 8.059, 6.454, the sixteen-year Q table, "compression ratio" as the paper's headline |
| **D17** | That the contrast survives severity standardisation, the product-mix bound, the geographic bound, both securitisation instruments and all denominator conventions | these robustness statements bounded a reading that is no longer licensed; they may not be carried as residual support | 4.281, 5.600, 4.148, 12.960, 3.957, 5.774, 34.168 |
| **D18** | That the least-favourable cell over 6,720 derived definitional cells gives 1.647 in the registered window | same | 6,720, 107,520, 1.647, 1.650, 2.512, 0.297 |
| **D19** | That the 2016 regulatory boundary move does not explain the contrast because the break is larger in the regulated book | superseded: the differential shift at the documented date is the material quantity and it fires | "the break is twice as large in the regulated book", -0.978, -0.487 read as exculpatory |
| **D20** | That the conversion rate from arrears to possession is a regulatory variable rather than a market constant | this is the interpretive reading round two overturned | the sentence in any form, and the financial-stability framing built on it |
| **D21** | rho_stable = 3.62 as a restricted headline | explicitly not licensed by the adjudicated run | 3.6175, 3.62, 3.1941, 3.5962, 3.3739 quoted as results |
| **D22** | The mechanical band that each uninformative interval would have carried | the run recorded it in JSON precisely so it could not be quoted | "COLLAPSES" as a verdict on the real MLAR panel |
| **D23** | The old target ladder and the old framing | the paper is no longer a finance paper | "Journal of Financial Stability", "Journal of Banking and Finance", "Journal of Housing Economics", the title "Same Courts, Same Market, Same Years" |

### D-Group 4. Method statements that must not survive

| id | dropped claim | why |
|---|---|---|
| **D24** | That the previous draft's least-favourable cut was computed over the space the pipeline varies | it was hand-written and omitted at least three dimensions the pipeline varies |
| **D25** | Any statement that the cross-country arm is retained as a limitation, a motivating example or an illustration | protocol v2 requires withdrawal to be complete, and the previous rebuild's own record shows withdrawn claims surviving verbatim in unedited sections |
| **D26** | The four-jurisdiction framing in the workspace directory name's implied scope | the workspace directory keeps its name for path stability; no manuscript text may describe the paper as an international comparison |

### D-Group 5. Struck at rounds three and four, and demoted here from section 6

Added 2026-08-02, after `attacks/CERTIFICATION-REPAIR-ROUND.md`. Groups 1 to 4
carry rounds one and two; this group carries the round-3 and round-4 strikes,
which section 6 had gone on registering as live claims. Each entry below names
the claim it demotes, and section 6 now carries a STRUCK pointer in its place.
The first block is claim-numbered. The second block is the additions layer of
the round-4 certification, which strikes quantities rather than numbered claims.

| id | dropped claim | why | sweep targets |
|---|---|---|---|
| **D27** | C4, that the straddling contrast is exactly the product of the two label-stable segment contrasts and the excised bridge, the tiling identity, holding with a log residual of 0.0 in all four registered variants | M4 OVERTURNED; the certification dropped C4 from the claim list entirely rather than weakening it | "tiling identity", "log residual of 0.0", `tiling_identity_log_residual` quoted as a result. RETAINED USE: the multiplicative decomposition remains the procedure's run-validity gate at section 5 step 3, under that name and never as a finding |
| **D28** | C8, that the documented 2016 move is visible as a differential level shift of the size the register set in advance as material | M8 OVERTURNED | 0.5182, 0.6899, 0.3466, 0.46868, 0.7014, 0.2359, and the gamma_R minus gamma_N difference quoted as a finding at either candidate date |
| **D29** | C21, that a documented perimeter move acting alone is sufficient to manufacture a published headline contrast of the size and direction the original specification predicted | M21 OVERTURNED | "2.6 to 3.9", "between 2.6 and 3.9", "the range the original specification predicted", "the prior the original specification disclosed". PERMITTED: control A's own 2.9767, always labelled synthetic |
| **D30** | C22 in its round-3 wording, that reporting rho_stable = 3.62 as a restricted headline is not licensed | C22 narrowed at round four to the bound-ratio statement; the restricted point estimate may not be named at all, so a refusal to report a named value is itself a naming | 3.62, 3.6175, 3.1941, 3.5962, 3.3739 quoted as results, and rho_stable quoted with any point value |
| **D31** | C25, the undocumented break scan and its firing counts | M25 DROPPED under its own registered drop condition: no rung of the planted-shift ladder clears the registered null p99 (14, 16, 16, 16, 16 against 21.0, 28.01, 29.0, 29.0, 29.0) | "9 of 45", "11 of 45", the quarter label 2015Q4 in every form including any use of that break at M28 or elsewhere, and 0.41044 presented as a firing. PERMITTED: 0.41044 ONLY inside M25's mandatory statement, as the observed maximum the detection floor exceeds |
| **D32** | C28, that documentation-first segmentation and break-search segmentation produce different segmentations and different verdicts on this series | M28 OVERTURNED, and M25's drop then removed the second term of the comparison | the quarter label named at D31, quoted as the largest data-driven break, and the paired comparison of the publisher's own date against it |
| **D33** | C32, that the procedure run unchanged on the second series returns a terminal state with its four positive controls passing | M32 VOID, recorded by the section 6 coupling on M30 and not computed | "the Irish panel", and any contrast, verdict, segment, bridge, dispersion, floor outcome or terminal state for that series |
| **D34** | C34 as a dispersion claim, that the overdispersion of published possession and foreclosure count series is far above Poisson as a rule so interval-based readings of them are systematically overconfident | M34 OVERTURNED; only the bare count survives | "far above Poisson as a rule", "systematically overconfident", and any reading of the panel as a statement about published statistics in general. PERMITTED: the count form alone, 245 of 245 with 222 unable to pass at any dispersion |
| **D35** | C36, that the consequence of R2-A3's recorded admissibility defect must be adjudicated before the paper leans on R2-A3 | M36 OVERTURNED; and the paper leans on R2-A3 for nothing, so nothing downstream depends on it | "which protocol v2 section 2 does not permit", "breach of protocol" |

| id | struck quantity | why | sweep targets |
|---|---|---|---|
| **D36** | C9 in its original form, that the pre segment is not contaminated so the integrity branch does not fire | M9 OVERTURNED. The branch cannot detect the shift it reads against at those dates, so its non-firing is uninformative. Now actively false rather than untested | 0.3363, 0.3429, 0.336268, 0.342909, "just below the 0.35 trigger", "the pre segment is not contaminated", "the integrity branch does not fire, so the segment is clean", and any reading of the branch's non-firing as evidence about the segment |
| **D37** | C10 as a tested quantity, that 13.7 per cent of the regulated arrears denominator arrives in the move quarter | M10 INADMISSIBLE, its claim-TRUE control returning WEAKENED where SURVIVES was required, and the WEAKENED band unreachable by construction. DROPPED AS UNTESTABLE, in the same terms as M29a | 13.7 per cent presented as attacked or confirmed, and any sentence implying an admissible attack stands behind +20,414.5 or -9,748.75. PERMITTED: the two workbook figures as arithmetic with no attack behind them |
| **D38** | The event-floor limb of C29 as an empirical result | DROPPED AS UNTESTABLE. It is an arithmetic consequence of two registered constants and belongs in Methods, labelled structurally empty | any sentence asserting the width floor binds before the event floor as a finding, "binding constraint" applied to the event-floor comparison, and any count for the cell in which the event floor fails and the width floor passes |
| **D39** | Superseded round-3 figures now contradicted by admissible attacks | the round-4 run supersedes them | the bridge interval [1.7276, 2.3248], "the bridge is decided", "all three reclassification conditions fire", and "15 of 21" or "16 of 21" read as reliability failures of the procedure. PERMITTED: 15 of 21 as a near-threshold power rate on SYN-B |
| **D40** | C26's executable line count | the supporting figure moved when `level_shift()` was repaired; C26 RESTATED to 690 with every certified property re-verified | 661. The sentence is now "zero matches across 690 executable lines" |
| **D41** | Two items on the register's own A8.4 MAY list, found unsupported on independent recomputation | struck by APPENDED STRIKE at `attacks/ATTACK-REGISTER-MEASUREMENT.md` A8.4, append-only, original text not overwritten | "a bank to non-bank reclassification is dated by the publisher to 2014Q2", "five documents and 53 statistical releases searched". RESTATED TO: the quarter is the release's own reporting period and is not carried by the quoted sentence; and 20 documents, 186 PDF pages, 16 release PDFs, one with no text layer, 19 searchable |
| **D42** | M11's printed whole-span dispersion and the interval it produced | the code takes the panel's whole common span, 69 quarters; the register fixes 68 | 331.1928, 0.558266, the interval [0.670966, 5.985667] as a pair. PERMITTED: 0.670966 alone, as M23's governing bridge lower bound, never attributed to M11 |
| **D43** | M29b's row count written unqualified | the 246 rows are 245 computed screening series plus one demonstration row | "246 series" unqualified, "245 of 246". REQUIRED FORM: "146 of the 246 rows read, those rows being the 245 computed screening series plus one demonstration row" |

TWO ADJUDICATED FALSE POSITIVES IN THIS FILE, recorded 2026-08-02 so that they
are not edited out by a later pass. `code/13_withdrawal_sweep.py` matches the
bare quarter label named at D31 wherever it appears, and will go on reporting
two occurrences of it in section 6 that are not the withdrawn break and must
stay:

- C5, where the label is the end of the publisher's own documentation date,
  quoted from the workbook's Notes sheet. Striking it would misquote the
  publisher.
- C15, where the label is the closing endpoint of the certified pre-segment
  window on which the dispersion of 152.79 is estimated. It is a window endpoint
  fixed by the documentation, not a break selected from the data.

Neither is a use of the break struck at D31 and D32. The sweep's own notes carry
the same two exclusions. The surviving count for this file is therefore expected
to be two, and a sweep reporting zero here would mean the record had been
damaged rather than cleaned.

The label is written out once in this file's drop register, at D31, and nowhere
else outside the two entries above. That is deliberate: the register must name
its target, but every avoidable repetition of a hard token inflates the sweep's
instance count and hides the two occurrences that actually need reading.

### Retained but reframed, and therefore NOT sweep targets

These numbers appear in the new paper with a different meaning and must not be
deleted by the sweep. The sweep must be claim-level. Restated 2026-08-02: three
entries moved out of this list to D-Group 5 when their claims were struck, and
one interval was replaced by the registered-window form.

- 5.6965 and 5.697: retained as what the published table asserts (C1), never
  as what the two books did.
- 1.6875 and 1.6845: retained as label-stable segment contrasts (C3), never as
  a conduct finding.
- 2.0040 and [0.6891, 5.8286]: retained as the excised bridge (C11), on the
  registered 68-quarter window. The round-3 printed interval is superseded and
  the round-4 printed one is struck at D42.
- 280.05, 292.77, 152.79, 60.80, 18.13: retained as the dispersion finding
  (C14, C15), with C15 written as weakened everywhere.
- 0.7860, [0.775, 16.884], 9.047: retained as the width-floor failure (C12).
  The bound ratio to quote is M22's 21.78435; the object's C12 block records
  21.78437 and that value belongs to C12 alone.
- 2.9767 and 1.0623: retained as control A, always labelled synthetic (C18).
  C21's comparison of 2.9767 against a disclosed prior range is struck at D29.
- 0.732701 and 0.670966: retained as M23's bridge lower bounds under the
  registered and the governing dispersion (C23). Never attributed to M11 and
  never written as the pair struck at D42.
- +20,414.5 and -9,748.75: retained as arithmetic only, with no attack behind
  them (C10 dropped at D37). The 13.7 per cent form is struck.

---

## 8. Risks, stated before anything is computed

1. **The paper's own foundation may be inadmissible.** C36 records that R2-A3
   was marked admissible while its two-sided control had failed. R2-A3's
   OVERTURNED verdict is what triggered the restriction test. If an
   ADJUDICATOR now rules R2-A3 inadmissible, the restriction test remains valid
   on its own controls, but the narrative that round two overturned the
   interpretive reading must be restated as a weaker claim. This must be
   resolved before drafting, not during.
2. **A methods paper about not being able to answer is a hard sell.** The
   mitigation is the second application and the screening panel; if both fail,
   the honest paper is short and belongs in the Statistical Journal of the
   IAOS rather than the Journal of Official Statistics, and the ladder should
   be walked down rather than the claims walked up.
3. **The procedure is conservative by construction and its thresholds are
   choices.** The width floor of 0.20 exists to separate 1.50 from 2.20; a user
   whose decision needs less resolution faces a weaker floor. The paper must
   present the floor as a function of the decision, not as a universal
   constant, and must report what MLAR would return under a decision needing
   only a factor-of-two resolution.
4. **The second series may return UNDERPOWERED too, and C33 may fail.** Then
   the paper's generality claim narrows to "the procedure is capable on
   constructed data and returns UNDERPOWERED on both real series tested",
   which is publishable but weaker, and must be written as such.
5. **Restriction removes real signal along with contamination.** The Mortgage
   Credit Directive was both a perimeter move and a conduct intervention; the
   procedure cannot separate them and no window restriction can. This is
   already registered as clause 1 of the original register's "why this test can
   fail" and must be carried into the manuscript verbatim in substance.
6. **Screening-panel comparability.** phi is not scale-free across series with
   different periodicities, trend behaviour and seasonal structure. H is
   defined to be comparable because it is a ratio against what each series'
   own counts can carry, but the ADVERSARY should attack exactly that, and the
   registered attack should include a construction where H is comparable by
   design and one where it is not.
7. **Reference verification.** The previous draft carried five unverified
   references out of 25. The new paper's citations are to official statistics
   methodology and to publisher documentation, and every one must go through
   the reference-verification agent before G4, with the publisher documentation
   cited by sheet, row and quarter rather than by URL alone.

---

## 9. Stage gates and role assignment

Protocol v2 separation of duties applies claim by claim. No agent holds two
roles on the same claim.

- **G0, this file.** DESIGNER. Question, estimands, data, procedure, claim
  list, drop list. Done 2026-08-01.
- **G1, data real.** ANALYST assembles the second series panel and its data
  dictionary, retrieves and transcribes the CBI documentation chronology with
  page-level provenance, and extends `data/raw/MANIFEST.md`. Produces no
  ratio, no rate and no verdict. Section 3.3 is evaluated here and the fallback
  to (b) is taken here if it fires.
- **G2a, registration.** ADVERSARY, blind, writes
  `attacks/GENERAL-DIAGNOSTIC-REGISTER.md` covering every claim tagged NEW,
  each with its exact computation, its numeric falsification condition and its
  required positive control. Sees this SPEC and the data dictionaries only.
- **G2b, run.** ANALYST implements and runs the registered computations
  unchanged, including the four transferred controls on each series, and emits
  one machine-readable object per series.
- **G2c, adjudication.** ADJUDICATOR, who wrote none of the above, reads each
  statistic against its registered threshold and records the verdict
  mechanically.
- **G3, draft.** Manuscript for the Journal of Official Statistics. Mandatory
  nearest-neighbour re-scan by topic and by data source, including an explicit
  positioning against UK-39 per section 3.5, and a reference-verification pass.
- **G4, formatted.** Docx via the shared converter; visual abstract; the
  procedure released as the artefact with its four controls as its test suite.
- **G5, red team.** Three referee personas for the Journal of Official
  Statistics, one of whom must be a producer of official statistics rather than
  a user. Response to reviewers documented. Withdrawal sweep run against
  section 7's target list, repository wide, with every surviving instance
  reported. Only then submission-ready.
