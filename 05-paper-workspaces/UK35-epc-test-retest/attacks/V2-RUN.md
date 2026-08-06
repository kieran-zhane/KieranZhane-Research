# UK-35 protocol-v2 attack run, ANALYST record

Run 2026-08-06 against `attacks/ATTACK-REGISTER-V2.md` with its two amendments.
Python only, shared venv, SEED = 0, deterministic, no pip installs. Both controls
were built and run for every attack BEFORE the real population was touched,
through the same code path, with no parameter, floor or threshold changed between
control and application.

## 1. Admissibility gate

Eleven attacks return OVERTURNED on their claim-false construction and SURVIVES
on their claim-true construction, as the gate requires.
| attack | claim | CONTROL-FALSE | CONTROL-TRUE | admissible |
|---|---|---|---|---|
| A1 to A7, A9 to A12 | K1 to K7, K9 to K12 | OVERTURNED | SURVIVES | yes |
| A8 | K8 | OVERTURNED | OVERTURNED | NO |

A8 fails the gate, so its verdict is not reportable and K8 is returned as
untestable by this attack. Section 3 sets out why.

## 2. Verdicts on the real populations

| attack | claim | statistic | verdict |
|---|---|---|---|
| A1 | K1 | MH RR 1.1107, 95 per cent 0.8570 to 1.4393; pc4 cluster bootstrap 2.5th 0.8102 | OVERTURNED |
| A2 | K2 | calendar-restricted MH RR: E&W 1.0233 (lo 0.9918), France 1.1569 (lo 1.1180) | WEAKENED |
| A3 | K3 | standardised E&W slope +0.2983 pp per month, HAC 95 per cent 0.2670 to 0.3297; France null | SURVIVES |
| A4 | K4 | r = R_zero / R_short = 1.3545, bootstrap 1.2844 to 1.4249 | OVERTURNED |
| A5 | K5 | every enumerated tier-1 minimum below its reported value, largest shortfall 6.447 pp | OVERTURNED |
| A6 | K6 | C\|D largest of six; excess exposure E = 3.4070 (reweighted 4.2874) | SURVIVES |
| A7 | K7 | Stuart-Maxwell p < 1e-16, D to C over C to D 13.6974, one-band share 0.8683 | SURVIVES |
| A8 | K8 | not reportable, attack inadmissible | INADMISSIBLE |
| A9 | K9 | constructed address key 1.7594 repeat dwellings per 1,000; published keys 0.0065 and 0.0067 | OVERTURNED |
| A10 | K10 | 0 of 13,797 links resolve; 0 of 100 API probes in dpe03existant, 0 in dpe-france | SURVIVES |
| A11 | K11 | minimum between-month over within-month ratio 6.3626 over the ten-cell grid | SURVIVES |
| A12 | K12 | twelve columns flagged across the two registers | OVERTURNED |

Tally: 5 SURVIVES, 1 WEAKENED, 5 OVERTURNED, 1 INADMISSIBLE. Eleven of twelve
passed the two-sided gate.

## 3. Attack by attack
### A1, K1, OVERTURNED

Population 1,108 Dutch characteristics-identical pairs, both certificates under
an NTA 8800 release, reproducing `nl_build_pairs.json` to the digit (rate
0.542419, twelve-category). Cross-release share 0.6661. The crude contrast is
large, 59.35 per cent against 22.16, a crude RR of 2.678, and it does not survive
the registered stratification. Of 104 strata on
gap band by Gebouwtype by first band, 72 have pairs in only one arm and are
dropped, leaving 32 with 738 exposed and 370 unexposed pairs. The pooled MH RR
is 1.1107 with a Robins, Breslow and Greenland interval of 0.8570 to 1.4393, and
the pc4 cluster bootstrap 2.5th percentile is 0.8102. Both trigger the OVERTURNED
branch. On this evidence the Dutch release boundary is a proxy for the gap and
for composition.

### A2, K2, WEAKENED

England and Wales: 222,029 characteristics-identical pairs at 1 to 730 days,
14,812 cross-era, crude RR 0.9991; on the 89,708 calendar-restricted pairs the MH
RR is 1.0233, lower bound 0.9918, which does not clear 1.00. France: 127,898
pairs, 10,274 cross-era, crude RR 2.0006; on 47,745 calendar-restricted pairs the
MH RR is 1.1569, lower bound 1.1180, which does. Exactly one register clears, so
the amended condition returns WEAKENED.

Recorded beside the verdict but not entering it: the registered exposure pools
all three England and Wales era boundaries while K2 names one, RdSAP 10 on
2025-06-15. Restricted to that boundary, 1,441 crossing pairs against 207,217
within-era, the calendar-restricted MH RR is 1.1019 with a lower bound of 1.0430,
which does clear 1.00. The verdict stands at WEAKENED as registered; the pooled
exposure is what dilutes it.

### A3, K3, SURVIVES

Direct standardisation to the pooled distribution of first band by property type
by gap band by transaction group, 967 cells. 28 of 171 England and Wales months
clear the registered 80 per cent coverage floor, the median month covering 73.4
per cent. On those 28 the standardised slope is +0.2983 percentage points per
calendar month, Newey-West lag-12 interval 0.2670 to 0.3297, above the +0.10
SURVIVES threshold. France through the identical procedure on 61 of 61 months
returns +0.0988, interval -0.0038 to 0.2015, a null, so the procedure does not
manufacture trends. The coverage floor is punitive and the kept months are not
contiguous; the regression is on the calendar month index, so the gaps are real.

### A4, K4, OVERTURNED

Ordering rebuilt on the certificate hash. 16,490 pairs share a lodgement day and
differ on the survey date, 4,596 of them characteristics-identical. Where
accumulated renovation is impossible by construction the restriction cuts the
rate from 39.09 to 19.04 per cent, a relative reduction of 0.5130, against 50.54
to 31.40 per cent on the 1 to 730 day population, 0.3787. r = 1.3545, dwelling
bootstrap 1.2844 to 1.4249. More than the whole restriction effect reproduces
where renovation cannot have occurred, so the OVERTURNED branch fires at nearly
three times its threshold. The original band-ascending sort key gives r = 1.3574,
so this is not an ordering artefact.

### A5, K5, OVERTURNED

The ast enumerator finds five interval windows named anywhere in `code/`: 1 to
730, 1 to 365, 1 to 90, 91 to 365 and 366 to 730 days. The pipeline's own
factorial iterates over two. RESULTS.md names no window absent from the
enumerated set, so the dimension audit at (c) is empty. The failure is at (b) and
(d): every enumerated tier-1 minimum falls below its reported value.

| basis and register | reported tier 1 | enumerated tier 1 | shortfall | winning cut |
|---|---:|---:|---:|---|
| stock, England and Wales | 25.60 | 24.4128 | 1.1872 | 1 to 90 days, fabric strict, band by property type |
| stock, France | 15.06 | 13.7282 | 1.3318 | 1 to 90 days, identical calculation release, unweighted |
| matched, England and Wales, 2026-06 | 44.12 | 37.6730 | 6.4470 | 1 to 90 days, fabric strict, band reweight |
| matched, France, 2026-06 | 28.24 | 27.2182 | 1.0218 | 1 to 90 days, tolerant, band reweight |
| matched, Netherlands | 24.15 | 21.9277 | 2.2223 | 1 to 90 days, seven category, unweighted |

The 1 to 90 day rung wins every one of the five. The stock figures 24.4128 and
13.7282 reproduce the 24.41 and 13.73 the wave-3 finding names for this paper.

### A6, K6, SURVIVES

On 207,217 headline pairs the six adjacent-band flip shares rank C|D first at
14.32 per cent, ahead of D|E 11.79, E|F 3.92, B|C 3.90, A|B 0.92 and F|G 0.49.
E, the C|D share over the mean of the other five, is 3.4070 unweighted and 4.2874
register-reweighted, both above the 2.00 SURVIVES threshold. The unweighted
population adjudicates; the reweighted profile agrees.

### A7, K7, SURVIVES

Ordering rebuilt on the certificate hash, then restricted to the 106,718 pairs
with a strictly positive inspection-date gap. Stuart-Maxwell p below 1e-16, D to
C against C to D 13.6974, 86.83 per cent of disagreements exactly one band: all
three SURVIVES conditions met. The control that randomises certificate order
within the pair returns p = 0.8459 and a ratio of 0.9873.

### A8, K8, INADMISSIBLE

Three of the four checks pass on the registered window path: zero sequence gaps,
no retained record at or below the baseline high-water mark of 19,743,253 (the
first retained sequence number is 19,743,254), all six ladder rungs reproduce to
the digit, and the two half-window pc4-cluster bootstrap intervals overlap
(0.1200 to 0.5302 against 0.2356 to 0.4615).

The self-pair audit does not pass, and two separate problems are recorded rather
than repaired. First, the check as registered is not implementable: it asks for
pairs whose certificate identifiers are equal or whose payloads match across 42
columns, and the EP-Online mutation feed publishes no certificate identifier and
carries twelve fields. The closest faithful version is payload identity across
every field the feed publishes on both sides, which is ten. On that definition
3,209 of 41,288 pairs, 7.77 per cent, have identical payloads against a threshold
of 0.1 per cent. Second, CONTROL-TRUE as registered is "the registered window
path on the unmodified capture archive", which is the real application, so the
true-side gate is an identity that returns whatever the real run returns. An
attack whose claim-true control is its own application can only ever be reported
as SURVIVES or as inadmissible, never as OVERTURNED. That is the mirror image of
the defect this protocol exists to catch. CONTROL-FALSE does discriminate once
built as the register describes it, see deviation 4.

### A9, K9, OVERTURNED

40 quarterly Scottish extracts. `OSG_REFERENCE_NUMBER` gives 9 repeat dwellings
on 1,388,558 distinct keys, 0.0065 per 1,000; `BUILDING_REFERENCE_NUMBER` 10 on
1,500,343, 0.0067 per 1,000. The constructed normalised address and postcode key
gives 2,635 on 1,497,656, 1.7594 per 1,000, above the registered 1.0 threshold,
so the attack returns OVERTURNED. Structural absence is not sustained at the
registered tolerance: about 0.18 per cent of address keys carry more than one
certificate and the two published keys do not find them.

### A10, K10, SURVIVES

13,797 non-empty `numero_dpe_remplace` values normalised and joined against
4,006,193 normalised `numero_dpe` values, 3,857,497 distinct. Zero resolve. 100
replacement keys drawn at seed 0 and probed against the live ADEME lines API
resolve zero times in dpe03existant and zero in dpe-france. Both SURVIVES
conditions met. The control that runs 100 certificate numbers known to be
present through the identical path resolves all 100 in the join and all 100 at
the API, so the join machinery works.

### A11, K11, SURVIVES

171 England and Wales months. Over the 5 by 2 grid of minimum-pairs filters and
raw against detrended series the minimum ratio of between-month to mean
within-month standard deviation is 6.3626, at the unfiltered detrended cell,
above the 5.0 SURVIVES threshold. The statistic is the minimum over the grid, so
no filter choice is favourable.

### A12, K12, OVERTURNED

All 93 England and Wales register columns and all seventeen dpe03existant
columns held on disk were profiled on cardinality, modal frequency, Gini of the
value-count distribution, date parse rate, numeric parse rate and geography
resolution. No hand-written field list anywhere. Seven England and Wales columns
exceed the cardinality window and are excluded by the rule: certificate_number,
address1, address2, address, postcode, lodgement_datetime, uprn. Twelve columns
satisfy every clause of the flag rule, so the attack returns OVERTURNED.

England and Wales, distinct values and Gini: address3 (139,314, 0.803), posttown
(27,181, 0.978), local_authority_label (320, 0.340), mainheat_description (1,921,
0.997), walls_description (736, 0.981), roof_description (586, 0.970),
floor_description (513, 0.987), lighting_description (437, 0.941),
hotwater_description (187, 0.986), mainheatcont_description (112, 0.944),
main_heating_controls (112, 0.944). France:
type_generateur_chauffage_principal (145, 0.872).

The adjudicator should read this for what it is. The rule was written to catch an
identifier hiding under an unexpected name and it fires on an address line, two
place-name fields and nine fabric and heating description strings. None is an
assessor or scheme identifier. What the run establishes is that the profile rule
is not specific enough to license an absence claim: a high-cardinality
categorical string that is neither date nor number nor geography code is a very
large class and both registers are full of them.

## 4. What the run says about the claim set
Five attacks return OVERTURNED. K1, the Dutch release boundary, is a gap and
composition artefact once stratified. K4, the characteristics-identical bound,
fails its own placebo in England and Wales as it already had in France. K5, the
least-favourable-cut minimum, is truncated in every register and basis by between
1.02 and 6.45 percentage points. K9, Scotland's structural absence of repeats, is
contradicted by a key the publisher does not use. K12's attack fires on address,
place-name and fabric-description columns rather than on anything that could be
an assessor identifier, so it shows the profile rule is not specific enough to
carry an absence claim rather than that an identifier exists.

K2 is halved: the contrast holds in France and not in England and Wales on the
pooled era exposure, though the single boundary K2 names clears in both. K3, K6,
K7, K10 and K11 survive as registered. K8 is untestable by the attack written for
it, because that attack's claim-true control is its own application.

## 5. Deviations, with reason and closest faithful version
1. **A3, French standardisation cells.** France publishes no transaction type, as
   RESULTS.md records, so the French arm standardises on first band by
   `type_batiment` by gap band. England and Wales uses all four dimensions.

2. **A3, month index.** Fitted on the calendar month index, so months dropped by
   the coverage floor leave a real gap; fitting on position would treble the
   slope.

3. **A9, England and Wales control keys.** No `BUILDING_REFERENCE_NUMBER`
   analogue is published, so CONTROL-FALSE runs on `uprn` and the constructed
   address key. Both exceed the threshold by over two orders of magnitude.

4. **A8, CONTROL-FALSE window.** `--replay-all` on the registered window is a
   no-op: the window opens on 2026-07-01 and the 8,906 pre-anchor records sit in
   the 2026-06-30 file, so nothing is re-included and the control returned the
   real result exactly. It was run as `--from 2026-06-30 --replay-all`, which is
   what the register describes in words. So built it discriminates: self-pair
   share 16.05 per cent on 45,837 pairs, first retained sequence number
   19,734,348 below the high-water mark, 30 ladder mismatches.

5. **A8, self-pair definition.** No certificate identifier and no 42-column
   payload exist in the source. Closest faithful version in section 3.

6. **A9, CONTROL-TRUE generator, corrected once.** The first synthetic register
   drew 1.5 million rows from an address space of about 3,200 combinations, so
   distinct dwellings shared an address key and the control returned OVERTURNED at
   958.3 per 1,000, violating its own registered description, "exactly one
   certificate per dwelling". The generator was corrected to give every dwelling a
   distinct address with formatting noise only, and returns 1,500,000 distinct
   keys and zero repeats. A construction corrected to match its definition, not a
   threshold moved; the first attempt is recorded in the results JSON.

7. **A10, source of the replacement key.** The 34-departement download does not
   carry `numero_dpe_remplace`; only the dept-17 extract does. Replacement keys
   come from dept 17 and are joined against the full download plus dept 17's own
   certificate numbers, 4,006,193 normalised values, 3,857,497 distinct.

8. **A12, French schema coverage.** Only the seventeen selected dpe03existant
   columns are on disk; the rest of the published schema was never downloaded.

9. **A12, geography resolution.** Operationalised as a value-pattern test: a
   column resolves when at least 90 per cent of its distinct values match an ONS
   GSS code, a UK postcode, an INSEE departement code or a five-digit INSEE
   commune code. Written and coded before any real column was profiled. It does
   not credit a column of geography LABELS, which is why local_authority_label is
   flagged.

10. **A12, parse rates and cardinality cap.** Date and numeric parse rates use a
    deterministic per-column sample of up to 20,000 values. Distinct counting
    stops at 200,001, one above the top of the flag window, so the flag rule is
    exact and memory is bounded.

11. **A6, adjudicating population.** The register asks for both profiles but not
    which sets the verdict; the unweighted headline population adjudicates and
    the reweighted profile agrees.

12. **A1 CONTROL-FALSE permutation.** The cross-release exposure indicator is
    permuted rather than `release_id_2`, preserving the exposure marginal exactly.
    All twenty-one seeds return OVERTURNED at 4,000 replicates, the number the
    application uses.

13. **A2 and A4 population definition.** "The characteristics-identical
    short-interval population" is the characteristics restriction plus the
    interval, with the within-method mask applied identically to both arms of
    A4's ratios so the populations differ only by the restriction under test.

## 6. Files
Scripts `code/v2/` (`v2lib.py`, `enumerate_cuts.py`, `a00_ew_rebuild_hash.py`,
`a01` to `a12`, `collect_v2.py`); frozen toy pipeline for A5 CONTROL-TRUE at
`attacks/toy_pipeline/`; per-attack JSON in `results/v2/`; consolidated
`results/v2_results.json`. The England and Wales panel rebuilt with the
certificate-hash tie-break is `data/processed/ew_pairs_hash.parquet`, 5,283,737
pairs, headline n identical at 207,217, headline rate 0.313985 against 0.314699
under the original sort key.
