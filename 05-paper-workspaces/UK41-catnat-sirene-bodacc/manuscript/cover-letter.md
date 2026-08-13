# Cover letter

To the Editors, Data and Policy

Dear Editors,

I am submitting "Three Registers and One Certification Regime: What a French CatNat, SIRENE and BODACC Linkage Can and Cannot Measure" for consideration as a research article.

## What the paper is

France has run a state catastrophe-certification register since 1982, in which every commune-level recognition of a natural catastrophe is a dated legal act and the legal trigger for a mandatory compensation regime. The paper builds and releases the first open three-register join of that record to the national firm census and the open insolvency event record: 247,701 certification acts, a 22,294,044-row establishment universe carrying both the physical establishment address and the legal-seat address, and 242,120 deduplicated insolvency opening judgments, from 1.31 GB of open data that requires no account at any source.

The paper is about what that linkage supports. It is not a disaster-impact paper and it makes no causal claim. I think it fits Data and Policy for three reasons.

First, the deliverable is the build and its documented geometry. The seat commune differs from the establishment commune for 10.469 to 11.336 per cent of exposed rows and lies inside the control set for 2.730 to 4.077 per cent, reported as bands over an enumerated twelve-cell grid of handling rules rather than as a single number. Nearly a fifth of exposed rows, 19.512 per cent, belong to firms spanning several communes, and those firms carry 32.342 per cent of the events. These are the quantities anyone joining a hazard record to a firm register needs, and they are rarely published.

Second, the paper's central result is negative and is about method rather than about France. Studies that compute an estimate under one address convention and again under another routinely report the difference as an address bias. That difference has a mechanical floor, because the two estimates are computed on overlapping but different subpopulations. Testing against that floor by permuting destinations at random across the same 45,530 misassigned rows reproduces 89.5 per cent of the observed discrepancy, and the discrepancy covers zero in three cohorts of three. The test is cheap, it needs only the register's own reassignment share, and it should accompany any such comparison.

Third, the paper reports a specification envelope rather than a robustness table. The one substantive margin that survived adjudication was assessed on six cells. Deriving the specification space from the estimation code by static inspection gives 768 admissible cells of a 1,440-cell product, and evaluating the margin on all of them widens the range from -2.4547 to +2.1838 out to -24.9817 to +25.3755 per 1,000. A conventional one-at-a-time robustness walk reaches 13 of those cells and would have understated the top of the range by 24.5439. I believe that comparison is of general interest to a readership concerned with how evidence from administrative data is reported.

## What was removed, and why the paper says so

The manuscript is written to the adjudicated outcome of a two-round adversarial protocol under which each claim carried a numeric falsification condition and each attack had to overturn a synthetic world built so the claim is false and survive one built so it is true. Attacks failing either control were deleted with their claims. Section 6.5 separates three things that are commonly run together: one claim overturned by an admissible attack, one dropped because no admissible test of it exists, and one quantity that is not published by the source register and therefore was never claimed. An earlier draft of this work carried an address-artefact result and an insolvency estimate; neither survived, and both are recorded as removed rather than quietly dropped.

## Data, code and declarations

All three registers are open and require no registration. The retrieval manifest carries the source URL, retrieval date, byte count, sha256 digest, licence and coverage of every file. The pipeline is deterministic with a fixed seed, and the specification envelope reproduces the frozen base cell of the adjudicated attack to an absolute difference of 0.000e+00 on the point estimate and on both interval endpoints. The build recipe and the event-level aggregate panel are offered as a released artefact.

The work is my own, unfunded and independent. It has not been published elsewhere and is not under consideration at another journal. I have no competing interests to declare, and I am content for the manuscript to be handled under the journal's open peer review.

Yours faithfully,

Kieran Zhane
Independent Author
kieranzhane@gmail.com
