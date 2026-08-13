# Adversarial protocol v2: separation of duties and positive controls for attacks

Written 2026-07-31 in response to the wave-3 verification finding: nine of nine papers
failed independent verification, and every one carried between three and six attacks that
were incapable of producing a result contradicting the claim they were said to test.

The v1 rule was "pre-specify the attack before computing the result". That rule is necessary
and insufficient. It constrains WHEN the attack is written but not WHO writes it, and an
agent that owns both the result and its attack will, without any intent to deceive,
construct an attack the result survives. All thirty-nine unfailable attacks in wave 3 were
pre-specified. Pre-specification was never the binding constraint.

## The two changes

### 1. Separation of duties

Four roles, and no agent may hold two of them on the same claim.

DESIGNER writes the SPEC: the question, the data, the estimand, and the claim that will be
tested. Sees no results.

ADVERSARY writes the attack. Sees the SPEC and the data dictionary. Does NOT see the
analysis code, the results, or any number the analysis has produced. Writes, before any
analysis is run:
  - the confound the attack tests,
  - the exact computation,
  - the FALSIFICATION CONDITION as a number: "the claim is overturned if the statistic
    falls below X, or if the interval includes Y",
  - and the positive control required by section 2.
This is registered in the workspace as attacks/ATTACK-REGISTER.md and is not editable
afterwards. Later amendments are appended with reasons, never overwritten.

ANALYST implements and runs both the analysis and the attack exactly as registered. May not
alter the falsification condition. If the attack cannot be implemented as written, the
ANALYST records why and returns to the ADVERSARY, who amends the register in the open.

ADJUDICATOR, who has written none of the above, compares the computed statistic against the
registered condition and records SURVIVES, WEAKENED or OVERTURNED. The adjudication is
mechanical: it reads a number and a threshold. No judgement about whether the finding is
"really" fine is admissible at this step.

### 2. Positive controls for attacks

Every attack must be shown capable of failing before its result is admissible.

The programme already demands positive controls for designs. UK-36 is the model: its
deprivation gradient fires at a rate ratio of 2.04, which is what licenses reading its
label-gradient null as a real absence rather than a dead instrument. Attacks need the same
warrant, and did not have it.

For each registered attack the ANALYST must construct a case in which the claim is FALSE by
construction, run the attack on it unchanged, and show that it returns OVERTURNED. Acceptable
constructions, in order of preference:
  - a synthetic dataset built to embody the confound at a known magnitude,
  - a real subpopulation where the confound is known to dominate,
  - a permutation or relabelling that destroys the claimed relationship.
An attack that cannot be made to fail on any such case is not an attack. It is deleted from
the register and the paper reports that the confound was not testable, which is an honest
limitation and a publishable one.

This single requirement would have caught every one of the thirty-nine. An algebraic identity
returns the same verdict on synthetic data where the claim is false. A test whose result is
written as literals returns those literals whatever it is fed. A truncated factorial returns
its truncated minimum on a synthetic case whose true minimum lies in the omitted dimension.

## Three mechanical rules that remove judgement from the failure points

CANDIDATE SETS ARE DERIVED, NOT LISTED. Where a least-favourable cut is reported, the
candidate space must be enumerated programmatically from the dimensions the pipeline
actually varies, discovered by inspecting the code rather than by writing them out. The
script prints the winning cut beside every reported number. Hand-written candidate lists are
the single most frequent defect in this programme and are no longer admissible.

WITHDRAWAL IS A REPOSITORY-WIDE OPERATION. When a claim is withdrawn, a script greps the
entire workspace for its distinctive numbers and phrases and reports every surviving
instance. Wave 3 produced at least three claims recorded as withdrawn that survived verbatim
in sections the rebuild had not edited.

METHODS ARE CHECKED AGAINST CODE MECHANICALLY. Every statistic named in Methods carries the
script and line that computes it, and a check confirms the description and the computation
agree on scale, estimator and window. Wave 3 produced a paper defining a seven-band scale in
Methods while computing on twelve, and another computing one register's headline with a
different estimator from the other four.

## What this costs

More agents per claim and a slower cycle. The wave-3 evidence is that the alternative costs
more: three rebuild rounds on one paper, each finding the same defect class in a new place,
and a body of work whose claim-level status is unknown.

## A known gap: the gate checks the record, not the instrument

The submission gate's envelope check reads `attacks/ENVELOPE-CHECK.md` and confirms that the
extremes it records appear in the manuscript beside their winning cells. That is all it does. It
never runs the envelope script. So it cannot tell whether the script still executes, whether the
space it derives still matches the source it audits, or whether any of the declared dimensions
does anything at all. A paper can be gate-green with an envelope that bounds nothing.

Re-running every envelope script in the programme on 13 August 2026 found this on thirteen of
twenty-seven papers, in four classes.

**The script cannot be re-run.** UK-20 hard-coded a cache path containing a session UUID into a
per-session temp directory, so it depended on files no one else will ever have. UK-1a pointed at a
`lodgement.parquet` present nowhere in the workspace. UK-07's write-up cited a generating script
that does not exist. All three papers promise a code release; a referee could reproduce none of
them.

**The space no longer matches the source.** UK-11 raised `UnderEnumerationError` on eleven
unclaimed constructs, UK-15 and UK-19 on two each, UK-38 on one. Repair rounds had changed the
pipelines and nobody re-derived the spaces. An envelope derived from a file that has since been
rewritten bounds nothing, however carefully it was derived at the time.

**A dimension is inert because of a bug.** UK-22 carried three at once: a level string the
dimension never took, so every cell evaluated one branch; a dimension the statistic never read;
and a dimension applied to the wrong column, an age-in-years threshold tested against capacity in
megawatts. Its published minimum was wrong and, worse, the manuscript cited the envelope as
independent corroboration of the paper's own one-at-a-time sweep. The two agreed because the bug
had collapsed the envelope onto the sweep.

**A dimension is inert because the statistic genuinely does not depend on it.** UK-26's four-cell
space is degenerate to six decimal places. UK-33's denominator changes its Kendall tau in none of
184 paired comparisons, which is coherent for a rank statistic over six points. These are findings
worth publishing, not defects.

`candidate_space.extremes()` now raises `InertDimensionError` on any grid dimension that never
moves the statistic. It cannot distinguish the third class from the fourth, and it does not try:
it refuses, and the author records which it is with `inert_ok={"D_name": "reason"}`. That is the
same discipline the enumerator already applies to under-enumeration. The remaining hole is that
nothing yet forces the script to be re-run before a paper is called ready, so re-running every
envelope belongs in the release check rather than in someone's memory.

The general lesson is the one the whole protocol keeps relearning. A verification instrument is a
claim like any other and needs its own falsification test. The star-shaped envelope was caught by
building a tool; the tool's own dead branches were caught only when a paper's agent read a
neighbouring paper's code for an unrelated reason.

## Status of existing work

Waves 1 and 2 were produced under v1 with lighter review. This protocol makes no statement
about whether those papers are correct. It states only that they were not verified to this
standard, and that describing them as submission-ready should carry that qualification until
they are.
