# Response to the adversarial verification pass

This paper was rebuilt in response to an internal adversarial pass conducted under a written protocol. An adversary role, working blind to the analysis code and to the results files, pruned a claim set of thirty-four candidate statements to five, wrote a falsification condition and two mandatory positive controls for each, and later appended an amendment adding four further controls and tightening one condition. An analyst role then implemented the register unaltered. Nothing below softens a finding: where a claim fell, it is withdrawn in the manuscript at the point it was made.

The responses are grouped by the point raised.

## MAJOR 1. Two of the paper's attacks could not have failed

Adversary: "each conditions the attacked population on not having experienced the counted event, so the attacked rate is bounded above by the naive rate with probability one and the ratio can only fall."

Agreed, and this is the most consequential finding of the pass. The earlier draft's two attacks were cohort-horizon matching and commitment-stage matching. A cumulative incidence function is monotone non-decreasing in the horizon, so reading the United States rate at a shorter horizon can only lower it. The committed cohort excludes by construction the projects that withdrew before signing, so conditioning on it can only lower the rate again. No numeric threshold separating the verdict labels was ever fixed in advance, so the labels were attached to the numbers after they were seen.

Action: both verdict labels are withdrawn as claims. The rates themselves are retained and printed as a descriptive atlas with no verdict word attached to any row. The script that produced them was rewritten to remove the verdicts, the comparison rhetoric and the cut that was published as least favourable, and its outputs were regenerated. The withdrawn strings are listed in the repository so a sweep can confirm they survive nowhere.

## MAJOR 2. The cut published as least favourable was chosen from a hand-written list of seven, and is withdrawn

Adversary: "the sensitivity table is seven rows. The pipeline varies at least six dimensions ... The Irish exit dimension is the one omitted from the least-favourable search, and the paper computes and prints its other level elsewhere in the same document."

Agreed, and the pass went further than the point required. Two independent exercises now replace the hand-written list. The registered grid enumerates the specification choices from the panel builder and the data rather than from a list, giving 5,216 cells of which 1,760 are stage-matched; 710 of those breach the parity claim, 402 with an interval lower bound above 1.00 and 308 with an upper bound below 1.00, and the stage-matched point ratios reach 15.8868. The envelope check then evaluates the same ratio over the product space the pipeline's own source carries, 576 cells, all admissible and all evaluated.

The result is that the previously published reading of 1.6626 sits 9.5124 below the maximum of its own space, which runs from 0.0000 to 11.1750. A one-at-a-time star through that cut reaches 15 of the 576 cells. Both true extremes lie outside the star.

Action: the least favourable cut and the universal parity claim are both withdrawn. The manuscript now states the stronger and less comfortable conclusion, which is that the ratio is identified in whichever direction the cut selects and therefore cannot carry a claim about queue design in either direction.

## MAJOR 3. Is the never-committed stratum a recording artefact

Adversary: "If the register under-records agreement dates, projects that did commit fall into the never-committed stratum, inflating both the mixture weight and the stratum rate."

The confound is real and it is large. Commercial operation is a known-positive class, since a project in operation has necessarily executed an agreement, and 56.91 per cent of the 4,191 cohort rows in that class carry no agreement date. The failure runs from 0.0688 in MISO to 1.0000 in SPP. Correcting the flag within region moves the three stratum statistics from 0.8234, 0.7881 and 0.3386 to 0.2959, 0.8404 and 0.6533.

All three controls cleared before the result was admitted. Blanking the agreement date on 40 per cent of the rows that carry it gave 0.7516 and the required overturn; repairing every operational row gave 0.0000 and the required sustain; and the amendment's differential control, concentrating the blanking on 650 of the 2,602 non-withdrawn rows that carry the date, gave 0.6762 and the required overturn.

One further point from the amendment is accepted and recorded: only one of the attack's three overturn triggers could fire under the registered correction, so this is one test clearing its threshold by a wide margin and not three independent tests agreeing.

Action: the mixture weight and both stratum rates are withdrawn. What replaces them is the diagnostic itself, promoted to a finding, and a caveat carried at the point each affected number is stated rather than in a limitations section. A separate note records that the figures in the earlier draft were computed with a commitment flag that also counted operational status, which is the recording repair applied to one status class only.

## MAJOR 4. The composition decomposition is an algebraic identity

Adversary: "The A_comm terms cancel and the product is the naive ratio itself. The identity holds for any four numbers whatever, so no data could have contradicted it."

Agreed. The decomposition and the mixture reproduction both have zero degrees of freedom and reproduce their totals by construction.

Action: both are removed from the paper entirely rather than demoted. The manuscript contains no composition factor and no exactness rhetoric.

## MAJOR 5. Is the date-complete footprint a selected subpopulation

This is the one methodological choice that came through intact. Status is complete in every region even where the date is not, so the lifetime withdrawn share tests the restriction directly: 0.7125 inside the footprint on 11,079 rows against 0.7049 outside on 11,200, a difference of 0.0076 against a band fixed in advance at 0.0200. The claim-false control, a mask built from the data as the four regions with the highest withdrawn share, gave 0.0703; the claim-true control, a random mask of the same size, gave 0.0065. The amendment attached a pre-committed consequence to the first of these so the threshold could not be moved after the number was seen.

Action: retained and reported as a survivor, with the capacity-basis difference of 0.0236 printed alongside and adjudicated nowhere.

## MAJOR 6. Does the crosswalk describe the registers as delivered

The crosswalk's decisive row is that Great Britain records no exit. A nine-term lexicon applied to every string column of the consumed panel matches 0 of 11,801 project-snapshot rows across its 10 string columns. The Irish restatement carries exactly five statuses and the United States register exactly the four documented values after the unknown residual is dropped.

The amendment's objection here was that the original controls proved sensitivity at fifty per cent rather than at the threshold. That control was added: one string column carrying a termination token on 118 of the 11,801 rows returns 0.0100 against a threshold of 0.0050, confirming that the scanner reads every string column including one it has never seen. Substituting the United States panel into the British slot returns 0.6352.

Action: retained and reported as a survivor. This is the paper's most durable output because it is a statement about delivered files.

## MAJOR 7. The attack on the British snapshot confound failed its own control

The attack designed to test whether the British exit rate depends on the entry snapshot is inadmissible. Its claim-true control, a synthetic panel in which exit is independent of the entry snapshot by construction at a probability of 0.086, returned a cohort range of 0.0356 against a registered band capping the range at 0.03. The band sits inside the noise floor of its own statistic: the binomial standard error of a rate of 0.086 is 0.0249 at the control's smallest cohort of 127 projects, and the statistic is the range of six such estimates. The licensing claim-false control did fire, returning 0.2109 against a designed spread of 0.18, so the statistic is not inert; it is the claim-true side that fails.

Action: the attack's computed result on the real panel is withheld from the manuscript and from its results files. The confound is reported as untested and the British exit share is printed with that label rather than with a stability claim. Repairing the attack requires a new falsification condition, which under the protocol is not a decision the analyst may take after seeing a number.

## MINOR 1. The commitment-stage gradient is forced in two of its three orderings

Accepted. The United States committed cohort is a subset of its request cohort defined by not having withdrawn early, so its rate must be lower, and the ordinal ranking of stages across jurisdictions is assigned by hand rather than derived. The gradient is now a table with that statement attached and is not read as a finding.

## MINOR 2. The strict against loose Irish comparison is not a swing

Accepted. The strict share of 0.0714 carries a Wilson interval of 0.0198 to 0.2265 and the loose share of 0.2143 one of 0.1021 to 0.3954, and those overlap across almost their whole length. Two point estimates that are individually indistinguishable are not a swing, and the reading is withdrawn. Both numbers remain in the crosswalk as register facts and the strict level now enters the derived specification space as a dimension.

## MINOR 3. The technology flip was selected after the fact

Accepted. The technology that reverses the contrast was chosen after inspecting which technology the Irish batch is heavy in, from the eight available. The technology table remains as description and the claim is withdrawn. The derived space shows the contrast moving under every dimension, not only that one.

## MINOR 4. The Irish full-batch bound

Recorded as a sourcing limit rather than a withdrawn claim, which is a distinction the protocol asks to be kept. The quantity exists; the open publications do not carry it. The initial list is 85 projects of which 84 parse, the contracted reports give progression rather than attrition, and 21 of the 84 reach the contracted list of 128 generators, a progression lower bound of 0.25.

## MINOR 5. Relationship to the companion British study

The British panel is consumed from a companion study in the same programme and is not rebuilt. That study defines queue exit as disappearance from the register, pools withdrawal, termination and administrative re-identification into it, and records that re-identification could not be checked on the earliest snapshots. This paper adopts that definition unchanged, cites rather than restates its findings, and reaches the same position on the one question the two share. No contradiction between the two was found.

## What the pass concluded overall

Two of five registered claims survived, two were overturned and one could not be tested. The adversary recorded in advance that a configuration in which the first and third fell would leave a data note rather than a paper. That is the configuration that occurred, and the paper has been rewritten as what remains: an atlas of three registers on their own terms, two released artefacts, and a recording diagnostic offered as a precondition for any future comparison. The frame was not stretched to keep a stronger result.
