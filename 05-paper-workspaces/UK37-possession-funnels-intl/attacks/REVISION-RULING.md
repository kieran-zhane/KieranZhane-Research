# UK-37 revision ruling: the screening panel, and the primitive's neutrality

Adjudicated 2026-08-02 under adversarial protocol v2 by an agent that wrote none of the
manuscript, the spec, the registers, the analyses or the three referee reports. Governing
adjudication attacks/CERTIFICATION-REPAIR-ROUND.md; authoritative object
results/measurement_final.json. I recomputed every number below from that object and from
code/meas/meascore.py rather than accepting the referee reports or the certification.
No git commands were run and no manuscript file was edited.

## Ruling in one line

Both challenges are upheld. The screening panel may not be carried as support for the
dispersion-not-counts thesis in any form; C26 survives with its warrant narrowed and C27
does not survive as written.

## Challenge one: the screening panel

### What I recomputed, from attacks.M34.real.series

246 assembled rows, 245 computed, 1 not computed, that one being the Ministry of Justice
mortgage repossessions row for the Mayors and City of London Court, which carries fewer than
two complete calendar years.

- Width floor. H_screen_at_phi_min_grid is below 1 on 245 of 245 computed rows. The largest
  value anywhere on the panel is 0.719255. predicted_width_floor is 'fail' on all 245.
- The allowance. I reproduced phi_max_screen two independent ways, as
  H_screen_at_phi_screen times phi_screen and as H_screen_at_phi_min_grid times phi_min_grid.
  The two agree to 0.0020 across all 245 rows. It is below 1 on 222 rows and at or above 1
  on 23. This confirms the certification's traceability route for 222.
- Event floor. 100 of 245 computed rows fail the event floor. The floor constant is
  confirmed at 25: the largest endpoint year minimum among failures is 24.0 and the smallest
  among passes is 25.0.
- Cross tabulation of (allowance below 1) against (event floor passes): (yes, no) 100,
  (yes, yes) 122, (no, yes) 23, (no, no) 0. All 100 event floor failures lie inside the 222.
- Dispersion. Panel median phi_min_grid 1.59591, first quartile 1.23592, third quartile
  2.51042. Median endpoint year minimum over all computed rows 30.0.
- The 222 group. Median endpoint year minimum 27.0 events, median phi_min_grid 1.549845,
  median phi_screen 7.358905.
- The 23 group. Median endpoint year minimum 3530.0 events, median phi_min_grid 36.71581,
  all 23 pass the event floor, grain 14 TSJ and 9 national, publishers 16 Consejo General del
  Poder Judicial, 4 Ministry of Justice, 2 FCA and Bank of England, 1 Instituto Nacional de
  Estadistica.
- Composition of the 246 assembled rows. Publishers: Ministry of Justice 214, Consejo
  General del Poder Judicial 21, Central Bank of Ireland 8, FCA and Bank of England 2,
  Instituto Nacional de Estadistica 1. Grain: court 210, TSJ 19, national 13, format 4. Over
  the 245 computed: Ministry of Justice 213, court 209, national 13.
- The certified wording holds empirically. 30 computed rows carry phi_min_grid below 1, the
  smallest being 0.29208, and all 30 are inside the 222; none of them passes the width floor
  even at its own sub-Poisson dispersion. So 'unable to pass at any dispersion' is not
  defeated by underdispersed rows on this panel.

Every figure the three referees quoted reproduces. The certifier's recomputation also
reproduces.

### Ruling

The panel points against the thesis and may not be carried as support for it.

The mechanical basis. The paper's thesis is a conjunction: the counts are ample, and
dispersion is what fails. On the primary series that conjunction is exhibited, at
phi_max_realised 18.13153 against an observed 280.05281, with the counts alone giving
0.0470. On the panel the same allowance is below 1 for 222 of 245 rows, which is the
statement that their counts alone fail the width floor at Poisson dispersion. The panel
median dispersion at the most favourable defensible specification is 1.59591, which is near
Poisson, and 100 of 245 rows fail the procedure's own event floor. The thesis condition
holds on 23 of 245 rows, and two of those 23 are the two books of the demonstration panel
itself, so net of the paper's own series it holds on 21 of 243.

Option (a), that the panel supports the thesis, is refused: it is contradicted by the object
at a ratio of 222 against 23.
Option (b), that it supports a different and narrower statement, is upheld in part, and the
narrower statement is about the screen and not about published statistics.
Option (c), that it must be demoted, is upheld as to every generalising use.

Three consequences follow mechanically.

1. Section 4.2 ceases to be a claim section. Its heading and its closing generalisation are
   struck, and what remains is a scope and coverage statement about the primitive.
2. The certified count may never appear without the contrary-direction disclosure attached
   to it, in the abstract, in section 3.7, in section 4.2 and in the conclusion. The
   certification licenses the bare counts and nothing built on them; a reader who meets 245
   of 245 and 222 with no disclosure builds the generalisation unaided, so the disclosure is
   not optional and is not a courtesy.
3. The disclosure sentences do not themselves require certification, because they are
   composition and scope facts that narrow the paper's reach rather than claims that extend
   it. They require only that they be computed and true, which I have verified. They may not
   be written with a generalising verb, and the event floor marginal must be guarded so it
   is not read as the structurally empty cell of M29a.

### Permitted sentences, exactly

Sections named are where each must sit. Nothing here may be paraphrased upward.

2.8, first use, mandatory:
"The panel is an assembly of 246 published possession and foreclosure count series from five
publishers and is not a sample of published statistics: 214 rows are Ministry of Justice
rows, 210 are at individual court grain, and 13 are at national grain."

3.7, the certified count, unchanged and retained:
"Applied to that panel the screening primitive is reportable only as a count: 245 of 245
computed published series fail the width floor, with 222 of them unable to pass at any
dispersion and 23 retaining the arithmetic capacity to pass."

3.7, immediately following, mandatory:
"The panel fails for a different reason from the one diagnosed on sheet 1.7. The 222 are the
rows whose counts alone are insufficient at Poisson dispersion, their median smaller
endpoint year total is 27 events, 100 of the 245 computed rows fail the procedure's event
floor of 25, and the panel median dispersion at the most favourable defensible specification
is 1.59591."

3.7, guard, mandatory wherever the figure 100 appears:
"That count of 100 is a marginal and not a count for the cell in which the event floor fails
while the width floor passes, which section 2.4 records as structurally empty."

4.2, replacing the struck generalisation:
"The condition diagnosed on sheet 1.7, counts ample enough to permit a decisive interval
with dispersion the constraint that fails, is the minority condition in this panel: it holds
on the 23 rows retaining the arithmetic capacity to pass, and two of those 23 are the two
books of the demonstration panel itself."

4.2, the only positive statement the panel supports:
"What the panel establishes is a property of the screen and not of published statistics: the
screen was computable from published counts alone on 245 of the 246 assembled rows, the
single exception carrying fewer than two complete calendar years, so it can be run wherever
a producer has already released a count series."

4.2, replacement heading:
"4.2 What the screen can be run on, and what the panel does not show"

6, replacing the closing generalisation:
"The remedy sits with the producer. The screening count reported here shows that the screen
can be formed on published counts alone; it does not establish how often this table's
condition arises elsewhere, and on the panel assembled here that condition is the minority
one."

Abstract, replacing the current panel sentence, and requiring a trade because the abstract
stands at 199 of 200 words:
"On an assembled panel of 246 possession and foreclosure series its screening primitive
records 245 of 245 computed series failing the width floor, 222 of them unable to pass at
any dispersion, there on thin counts rather than on dispersion."

### Struck

- 4.2 heading 'The condition is not peculiar to one table'.
- 4.2 'no series in the panel is rescued by the counts it carries'. Uncertified and false:
  23 of 245 retain the arithmetic capacity to pass on their counts.
- 4.2 'It is also, on the evidence assembled here, the constraint that decides'. The clause
  carries the width floor over the denominator floor result into a panel generalisation the
  certification does not license.
- 6 'the screening count reported here suggests the condition is common rather than
  exceptional'.
- Any sentence in which the panel appears as evidence for the dispersion-not-counts
  diagnosis, in any section.

## Challenge two: the primitive's neutrality

### What I verified in code

- code/meas/meascore.py:46 sets K_SCREEN = 1.230769 as a module level constant.
- code/meas/meascore.py:797 sets sum_inv = 4.0 * (1.0 / P_first + 1.0 / P_last), and :798
  sets phi_max = ((FLOORS["width_se"] / K_SCREEN) ** 2) / sum_inv.
- The provenance is confirmed, not inferred. In meascore.py variant() the carrying factor is
  k = S / (L_pre + L_post) at :474. The object's primary variant V1 records S 16, L_pre 6,
  L_post 7 and k 1.230769. So K_SCREEN is the primary variant's own 16 over 13, transcribed
  as a literal. V1 also records sum_inverse_P_8cells 0.001456372 over 8 cells, being 2 books
  by 4 years, and phi_max_realised 18.13153. The factor 4.0 in h_screen inflates the two
  endpoint year terms to eight, reproducing that cell structure from a single book.
- The signature claim is true. inspect.signature(h_screen) is ['counts'], one argument.
- The branch claim is true. I parsed the module and enumerated every string literal
  appearing in any test: all are option labels, floor names, status strings and terminal
  states. Not one is a publisher, series or sheet identifier. h_screen contains exactly three
  branches, at :774 on fewer than twelve quarters, at :788 on fewer than two complete
  calendar years and at :794 on a non-positive endpoint total, each a property of the input
  series and none of its identity.
- The warrant is narrower than the claim. code/meas/atk_c.py:21 sets
  TOKENS = ["mlar", "fca", "cbi", "ireland", "irish", "second charge", "1.7"], seven lower
  case strings, and m26 substring matches them against the module's executable lines. I
  confirmed 690 executable lines, and that lines 46, 797 and 798 return zero token hits. The
  referee's characterisation needs one correction: the scan can see a numeric literal, since
  '1.7' is itself one, but it cannot see 1.230769 or 4.0 because neither is on the list.
- The constants are not tautological. Substituting the most permissive admissible values, a
  carrying factor of 1, which M29a establishes as the floor for k on every panel, and no cell
  inflation, 237 of the 245 computed series still fail the width floor and 207 still cannot
  pass at Poisson dispersion. At the registered constants the figures are 245 and 222.

### Ruling

The distinction between a branch and a constant is real and is defensible in print, and it
saves C26 but not C27.

A branch makes the module behave differently on different series according to which series
it is. A constant makes it behave identically on every series while calibrating that
identical behaviour to one series' design. The first is a neutrality defect and there is
none here. The second is a transportability defect and there is one here.

C26 SURVIVES as to its claim and must be narrowed as to its warrant. 'No series-specific
branch' is a claim about control flow, and no control flow in the module forks on series
identity. But the supporting figure is offered as 'zero matches across 690 executable
lines' with no statement of what was matched, and what was matched is seven publisher and
sheet names. As printed the figure reads as an exhaustive audit for series specificity and
it is a name scan. The claim stands; the warrant must be stated.

C27 DOES NOT SURVIVE as written. Its defect is not the signature clause, which is true, but
the clause 'computed from a published quarterly count series alone'. That is a claim about
what the value depends on, not about control flow, and it is false: the value depends on the
series and on two constants imported from one series' estimand geometry. The branch and
constant distinction does not reach it, because C27 never said branch.

The two challenges are one defect seen twice. The neutrality property is what the manuscript
uses at 2.8 and 4.2 to license running the screen across 246 rows from five publishers.
Neutrality of control flow does not license transporting an allowance calibrated to an
eight-cell design with k of 16 over 13 onto court level rows carrying a median of 27 events.
That is why challenge one's panel behaves as it does, and the two rulings must land together.

### Replacement sentences, exactly

C26 replacement, for 2.9, 1, 3.6 and 6 wherever the certified sentence is carried:
"The procedure is one module with no series-specific branch: a scan for seven publisher and
sheet identifiers returns zero matches across 690 executable lines, the sha256 is identical
before and after every run, all five terminal states are reachable, and eight of eight
controls pass."

2.9, mandatory rider, new:
"That scan searches seven lower case strings, mlar, fca, cbi, ireland, irish, second charge
and 1.7, so it establishes that no branch is keyed to a named series and not that no
constant in the module is taken from one."

C27 replacement, for 2.8 and 3.7:
"The screening statistic takes one argument, a published quarterly count series, its
signature accepting no segmentation, documentation or second-book argument, and compares
that series against a width-floor allowance fixed at the primary estimand's own geometry; it
agrees with the realised width-floor outcome on both books of the demonstration panel,
returning H_screen_at_phi_screen of 0.041911 and 0.104149, and differs by 6.49 per cent
across the registered comparability pair."

2.8, mandatory rider naming the constants, new, and which also discharges the blocking
Methods against code scale mismatch at meascore.py:797:
"Two constants in that allowance are taken from the primary estimand and are held fixed for
every series screened: the carrying factor 1.230769, which is the primary variant's own span
over the sum of its two label-stable segment lengths, 16 over 13, and a factor of 4 that
inflates the two endpoint year totals to the eight cells the primary estimand adjudicates
on."

2.8 or 4.2, permitted only as arithmetic recomputed in the pipeline and printed with no
attack behind it, in the same class as the C10 workbook figures:
"Those constants are identical for every series screened and do not decide the count: at the
most permissive admissible substitution, a carrying factor of 1, which section 2.4
establishes as the floor for the carrying factor on every panel, and no cell inflation, 237
of the 245 computed series still fail the width floor and 207 still cannot pass at Poisson
dispersion."

### Conditions on the last sentence

237 and 207 are my recomputation from the certified object. They are an adjudicator check,
not a registered attack, and protocol v2 forbids presenting them as one. The ANALYST must
recompute both inside the pipeline and print them as an unregistered sensitivity, or the
sentence is dropped. Dropping it costs the paper its answer to the near-tautology charge but
costs it nothing certified.

## What does not change

- The count sentence itself, 245 of 245 with 222 and 23, is certified and survives verbatim.
- C26's four properties, the sha256, the 690 lines, the five reachable terminal states and
  the eight of eight controls, all re-verified and all survive.
- M27's signature check and its two demonstration figures survive.
- Nothing in this ruling touches the UNDERPOWERED verdict, the single-series diagnosis at
  280.05281 against 18.13153 with counts alone at 0.0470, or the refusal to draw any
  conclusion about conduct regulation. That refusal held throughout and is not at issue.

## Notes for the ANALYST

- 'both series of the demonstration set' is replaced by 'both books of the demonstration
  panel' inside the C27 replacement above, which discharges that blocking item at 3.7 in the
  same edit.
- The certified sentence list in results/measurement_final.json carries C26 at index 17 and
  C27 at index 18 in their superseded forms. This ruling narrows both. The object is the
  authority on figures and this ruling is the authority on the wording that may carry them.
- The panel disclosure sentences must survive the withdrawal sweep. The figure 100 collides
  with no target; the phrase 'binding constraint' must not be attached to it, and the guard
  sentence is what keeps it clear of the target 'any count for the cell in which the event
  floor fails and the width floor passes'.
