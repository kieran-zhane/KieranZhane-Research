# UK-34 discovery: why the supervisory climate backtest was retired

Retired 6 August 2026 at v2 adjudication. Workspace
`05-paper-workspaces/UK34-supervisor-climate-backtest/`; register at
`attacks/ATTACK-REGISTER-V2.md`, run at `results/v2_results.json`.

## What the paper was going to be

A backtest of first-generation supervisory climate stress tests across the UK, the
euro area, the United States, Canada and Australia, resting on an index built from
each exercise's published projection arms so that projections could be compared with
realised outcomes on a common footing.

## What killed it, in one sentence

The index could never have been built, because the first generation of supervisory
climate exercises does not publish what it would have had to be built from, and the
Bank of England's CBES, the exercise the design leaned on hardest, publishes none of
it at all.

## The discovery, stated so it is useful to someone else

Across six supervisory reports the workspace assembled an arm table of 65 published
projection arms, coding resolution, earliest elapsed calendar node and level
anchoring for each. Read against that table, the exercises carrying a
sector-or-finer elapsed calendar node by 2026 are the ECB and the joint Bank of
Canada and OSFI exercise. They are not, as the paper assumed, CBES and the ECB.

CBES carries zero calendar node years across all thirteen of its projection arms,
and none of its seventy-eight pages carries a chart with a year axis. The
adjudicator confirmed this directly rather than inferring it. Anyone planning to
compare first-generation supervisory climate projections against realised outcomes
should establish, before designing anything, which exercises publish a dated node at
all. On present evidence most do not.

## What the adjudication actually found

Seven attacks were registered. Three were admissible under the two-sided control
gate; four were not, so their claims are untested rather than false.

Two of the three admissible attacks overturned their claims. The census claim is
worse than untested: it is contradicted by the paper's own arm table. The
machine-readability census is overturned as worded, seven qualifying objects
reducing to exactly one under an unaided table finder, an ECB annex listing
twenty-two industries as a NACE concordance.

Three things are certified and none of them is a paper. A replication check
reproducing a rank correlation imported from this programme's own UK-8 to within
0.0004. A null identification result: among nine published non-horizon properties of
the five exercises, exactly one, whether the jurisdiction is European, reproduces the
two-against-three partition, so at n equals five no property can be identified as
uniquely responsible for it. And an arithmetic power constant, the exact two-sided
five per cent critical Spearman correlation by full enumeration, 0.700 at n equals
nine and 0.786 at n equals seven.

That is a methods appendix.

## Two failures worth carrying forward

One attack could only ever return WEAKENED. Its registered jitter grid ran
0.067, 0.134, 0.268, 0.537, 1.073, 2.146, 50.0 basis points while both of its
decision boundaries sat at 25 and 50, so no grid point fell between 2.15 and 50 and
the winning value was 50 on any input whatsoever. A candidate grid must contain
points between the boundaries it is being read against.

Another set its passing threshold at 190 of 200 draws when its own boundary implies
an expected 180.6, giving a 1.2 per cent chance of passing on correct data. A
control threshold should be derived from the null it is testing, not chosen.

## What should be salvaged rather than retired

The arm table is real measurement infrastructure: 65 arms across six supervisory
PDFs, a twenty-two sector ECB digitisation, and exact permutation criticals. It
supports a narrow descriptive paper about what the first generation of supervisory
climate exercises actually published, arm by arm. That is a different paper with a
different question and it needs its own adversary registration: a census attack
testing membership rather than counting, a machine-readability attack requiring
projection values rather than tables, and a precision grid with points between its
own decision boundaries.

It should not be used to rescue this one.

## Do not resurrect

Do not rebuild an index over first-generation supervisory climate projections
expecting dated, sector-resolved nodes. Recheck the arm table first. If a second
generation of exercises publishes calendar nodes arm by arm, the design becomes
available again and the arm table is the place to start.
