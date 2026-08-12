# UK-36 envelope check

Run 2026-08-12 by the ANALYST at the measurement stage, after the v2 attack run
recorded in `V2-RUN.md`. Tool: `_shared-tools/candidate_space.py` v1.0, driven by
`code/v2/12_envelope.py`; machine output `code/v2/_envelope.json`; full tool
report `code/v2/envelope.log`. SEED = 0, single process, no network.

Reproduction before anything else. The evaluation machinery re-fits every cell
with the pipeline's own `poisson_gradient` from `code/g2_common.py`, and at the
four cells the paper's conditional row sits at it returns the paper's own
numbers: England and Wales 1.1140, Scotland 1.1176, France 1.0519, the
Netherlands 1.1068, against the published 1.114, 1.118, 1.052 and 1.107. The
England and Wales year-fixed-effects rung reproduces at 0.9494 and the within-gas
rung at 1.4805, again matching Table 3. Nothing below is trusted before that.

## 1 Withdrawn strings, listed before the sweep

`attacks/WITHDRAWN.txt` was written before any sweep ran, from `V2-RUN.md`
sections 1 to 5, from `ATTACK-REGISTER-V2.md` section 2 (the pruning list D1 to
D11), and from this file, which retires the least-favourable-cut device outright.
Twenty-one patterns. Sweep over the whole workspace using the gate's own suffix
list and its live-against-audit classification:

| outcome | count | where |
|---|---:|---|
| live survivors with no withdrawal marker | 0 | none |
| exempted by an adjacent withdrawal marker | 9 | `code/11_nl_g2_leg.py`, `code/v2/12_envelope.py`, `code/v2/_envelope.json`, `code/v2/envelope.log`, `code/v2/a7_dutch_construction.py` and its duplicate, `code/v2/a9_least_favourable_cut.py`, `manuscript/MANUSCRIPT.md` line 22 |
| audit-trail hits, passing by rule | 46 | `attacks/` |

The nine marker-exempt hits are all places where the withdrawn device is named in
order to record that it was withdrawn: the docstring of the Dutch leg, the
docstring and dismissal reason of the envelope driver and the two files that
serialise it, the two A7 headers naming the deleted vintage audit, the A9 header,
and the sentence in the manuscript's introduction that says an earlier draft
published the star's arms as least-favourable cuts. Twenty-eight live hits in the
previous revision were closed by rewriting the manuscript and RESULTS.md and by
re-running `07_g2_attack.py` after its verdict string was replaced; that re-run
reproduced `results/attack.json` byte-identically apart from the string itself,
which was checked and is recorded here.

The sweep was then repeated over the whole repository, outside this workspace,
across 2,063 markdown, Python and text files. Nine of the twenty-one patterns are
generic device or table-header vocabulary that other papers in the programme use
for their own claims, so the repository-wide arm was run on the twelve patterns
that name a UK-36 claim specifically. One survivor was found and closed:
`_shared-infrastructure/docs/EP-ONLINE-ACCESS.md` carried the withdrawn 99.9977
per cent vintage-audit rate in its account of the Dutch register. It is annotated
in place with the withdrawal and the reason rather than deleted, because that file
is the shared record of how the register was accessed. Nothing else survives.

Figures were regenerated after every text change rather than assumed unaffected,
because the gate reads figure-generating code and captions and cannot read a
raster. `code/9v_visual_abstract.py` reads its values from
`code/v2/_envelope.json` at run time and renders none of the withdrawn labels; it
names the four hand-chosen cuts only as withdrawn. Two consecutive builds produced
byte-identical output, sha256
`bd447ca466415c027c03ea0190643195edb8635ac3a28c87c4326d7f9136f4cb`.

## 2 The derived space

Every level was read off the pipeline's own source by an extractor, or computed
from the pipeline's own output files by `data_derived()`. The tool refuses a
hand-written list and it refused this space eleven times before it would build:
eleven varying constructs found by its audit were unclaimed by any dimension, and
each had to be claimed or dismissed in writing. Sources parsed, with sha256
prefixes: `code/07_g2_attack.py` 85a7c14a76be955e (audited), `code/11_nl_g2_leg.py`
90cd51f6f36e0066 (audited), `code/g2_common.py` 60075363eb58aa95 (levels only, not
audited, because it defines one estimator and varies nothing).

Five dimensions, all grid:

- `D_country`, 4 levels (ew, france, netherlands, scotland). Runtime-derived from
  the estimation samples the pipeline writes, anchored to the `SPECS` dict of the
  attack script, which names only three of the four legs.
- `D_rung`, 7 levels. The string keys the attack script assigns to its `rungs`
  container: the four ladder rungs, the gas-restricted all-fuel rung and the two
  within-gas rungs.
- `D_cut`, 6 levels. The string keys the robustness blocks of both analysis
  scripts assign: all rows, 2022 onwards, before 2022, the 2024 edition alone,
  England alone, live municipality codes alone. The Scottish and Dutch window keys
  name the same two windows as the English pair and were collapsed onto them with
  the reason recorded, because three identical restrictions are not three
  specifications.
- `D_conditioner`, 9 levels. Runtime-derived: every deprivation or income column
  the four samples carry, singly and as each sample's full set, with columns that
  are affine transforms of one another collapsed onto the standardised form the
  pipeline declares. The pipeline declares these as list literals, which are
  unhashable and which no extractor turns into levels, so the anchor is the site
  in the Dutch leg where two of them are constructed.
- `D_base`, 2 levels. Runtime-derived: the area-constant binary indicator the
  England and Wales sample carries, and the empty set the other three carry.
  `SPECS` declares `base_controls=['nation']` and `base_controls=[]`, again as
  unhashable list literals.

Full product 3,024 combinations. Eight exclusion rules, each carrying a kind from
the closed vocabulary and a written reason:

| rule | kind | cells excluded |
|---|---|---:|
| nation indicator exists only in England and Wales | out_of_universe | 1,134 |
| conditioner enters no formula at this rung | undefined | 656 |
| conditioner absent from the register | not_published | 444 |
| live gemeente-code restriction outside the Netherlands | out_of_universe | 252 |
| England-only restriction outside England and Wales | out_of_universe | 189 |
| gas stratum absent from EP-Online | not_published | 135 |
| window outside the editions the publisher issues | out_of_universe | 13 |
| nation indicator constant once one nation is dropped | degenerate | 7 |

194 cells admissible. 189 computable; the 5 that are not are gas-restricted
samples that fall below the estimator's minimum size once a single-year window is
applied, and they are counted rather than dropped silently. Eleven audited
constructs were dismissed in writing, among them the four keyword arguments that
name the outcome, the offset, the cluster key and the sample frame, which move
together with the jurisdiction and are that coordinate under another name, and
the hand-chosen least-favourable-cut dictionary itself, which is three cells of
this space rather than a dimension of it.

A one-at-a-time star through any base cell reaches 24 of the 194 admissible
cells, which is 12.37 per cent. Extremes read off that star are not bounds.

## 3 Extremes, machine readable

### 3.1 The whole derived product, 189 cells evaluated

| extreme | RR per +10pp | winning cell |
|---|---:|---|
| minimum | 0.5994 | Scotland, within-mains-gas exposure, 2022 onwards, mean deprivation rank, no nation indicator |
| maximum | 1.5718 | England and Wales, within-mains-gas exposure, before 2022, deprivation percentile, no nation indicator |

The minimum carries a 95 per cent interval of 0.3950 to 0.9097 on 90 area-years
across 30 councils, with a minimum detectable rate ratio of 1.8147. The maximum
carries 1.4499 to 1.7039 on 2,177 authority-years across 311 authorities, with a
minimum detectable rate ratio of 1.1223.

### 3.2 England and Wales, 63 admissible cells

| extreme | RR per +10pp | winning cell |
|---|---:|---|
| minimum | 0.9014 | gas-restricted sample with the all-fuel exposure, 2022 onwards, deprivation percentile, nation indicator in |
| maximum | 1.5718 | within-mains-gas exposure, before 2022, deprivation percentile, nation indicator out |

Interval on the minimum 0.8243 to 0.9858 on 1,244 authority-years across 311
authorities. The interval excludes one in 28 of the 63 cells and lies entirely
below one in 12.

### 3.3 Scotland, 47 admissible cells

| extreme | RR per +10pp | winning cell |
|---|---:|---|
| minimum | 0.5994 | within-mains-gas exposure, 2022 onwards, mean deprivation rank |
| maximum | 1.2036 | both confound layers, 2024 alone, mean deprivation rank |

Interval on the maximum 0.8251 to 1.7558 on 32 area-years. The interval excludes
one in none of the 47 cells and lies entirely below one in 10.

### 3.4 France, 39 admissible cells

| extreme | RR per +10pp | winning cell |
|---|---:|---|
| minimum | 0.9982 | within-mains-gas exposure with both confound layers, 2024 edition alone, poverty rate as the sole conditioner |
| maximum | 1.0764 | within-mains-gas exposure with both confound layers, all three editions, income and poverty together |

Intervals 0.8977 to 1.1100 and 1.0131 to 1.1436 respectively. The interval
excludes one in 8 of the 39 cells and never lies entirely below one.

### 3.5 Netherlands, 40 admissible cells

| extreme | RR per +10pp | winning cell |
|---|---:|---|
| minimum | 0.8910 | both confound layers, 2022 onwards, income as the sole conditioner |
| maximum | 1.3112 | year fixed effects alone, 2024 alone, income as the sole conditioner |

Intervals 0.5724 to 1.3870 and 0.8343 to 2.0607 respectively, with minimum
detectable rate ratios of 1.8818 and 1.9076. The interval never excludes one and
never lies entirely below it.

## 4 The star, measured against the space

Base cell: England and Wales, both confound layers, all rows, deprivation
percentile, nation indicator in. That is the cell the abstract's conditional
gradient sat at.

| quantity | value |
|---|---|
| star cells reachable | 24 of 194 admissible (12.37 per cent) |
| star cells evaluated | 11 of 189 (5.82 per cent) |
| star range | 0.9494 to 1.4805 |
| true range | 0.5994 to 1.5718 |
| true minimum below the star floor by | 0.3500 |
| true maximum above the star ceiling by | 0.0912 |

Both extremes lie outside the star. The star's own floor is the year-fixed-effects
rung at the base cell and its ceiling is the within-gas rung at the base cell,
which is exactly the pair a conventional robustness table would have printed.

## 5 The four withdrawn cuts, against their own jurisdictions

The previous revision published one hand-chosen least-favourable value per
jurisdiction. Each is above that jurisdiction's true minimum over the enumerated
space, which is what a hand-chosen worst case does, because the search that
produces it stops when the analyst stops.

| jurisdiction | withdrawn published cut | true minimum | published cut above the truth by |
|---|---:|---:|---:|
| England and Wales | 1.0236 | 0.9014 | 0.1221 |
| Scotland | 0.6744 | 0.5994 | 0.0750 |
| France | 1.0473 | 0.9982 | 0.0491 |
| Netherlands | 0.9413 | 0.8910 | 0.0503 |

Four of four. The device is retired rather than repaired: `V2-RUN.md` section 3
already recorded that A9's CONTROL-TRUE could not match an enumerated minimum to
a printed value at any usable tolerance, because a minimum over a hundred-odd
noisy cells has a large downward bias and a near-random argmin. What replaces it
is the range in section 3 above, with the winning cell printed beside every
extreme, and the share of the space whose interval excludes one.

## 6 What this envelope cannot see

Restated from the tool's own report, because a count that carries authority and
hides its blind spots is worse than the defect it replaces.

- L1. Only `07_g2_attack.py` and `11_nl_g2_leg.py` were audited. A convention
  fixed in one of the five register-build scripts, in the panel assembler, or in
  a shell wrapper is invisible here. The Scottish known-fuel denominator, the
  French implied-dossier construction and the Dutch modal-postcode rule are all
  such conventions, and only the last enters the space, as a cut level.
- L2. A convention varied by editing a file between runs is invisible. The three
  source fingerprints above are recorded so a later reader can tell what was read.
- L3. Three of the five dimensions are runtime-derived from the pipeline's own
  output files rather than resolved statically, and are flagged as such in the
  machine report.
- L4. Continuous parameters are enumerated only at the values the code names. The
  hundred-certificate mains-gas floor is one such parameter and it takes one value.
- L5. `g2_common.py` was read for names and not scanned for dimensions.
- L6. Dimensions realised by mutating global state rather than by a parameter are
  not visible as dimensions.

The space is therefore a LOWER bound on the true specification space, and the
range in section 3 is a lower bound on the true range.
