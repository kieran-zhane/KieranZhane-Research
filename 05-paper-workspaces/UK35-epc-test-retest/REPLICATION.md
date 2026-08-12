# UK-35 replication: the Dutch leg, its window, and how to rebuild it

This file states, without spin, what the Dutch leg of this paper rests on, why its
window is 29 days, what part of that is recoverable by anyone and what part exists
nowhere, and exactly which bytes produced the published figures. The England and
Wales and French legs are open-licensed bulk downloads and are covered by
`data/raw/MANIFEST.md` and `results/fr_download.json`; this file is about the
Netherlands, which is the only leg with a retention constraint.

## 1 The window, and why it is 29 days

The Dutch analysis window is 2026-07-01 to 2026-07-29. It is 29 days because that
is what the register retains, and for no other reason.

EP-Online publishes three products and no others. The monthly complete file holds,
for every registered building, the most recent certificate and nothing else. The
per-address lookup returns the single most recent label for one address or one BAG
addressable object. The daily mutation feed is a change stream over the complete
file, and it is retained for roughly one monthly cycle. There is no historical
archive endpoint, no date-range parameter, and no older complete file.

The retention was measured rather than assumed. Probing `DownloadInfo/{date}` day
by day on 2026-07-30 returned HTTP 200 for exactly 2026-06-30 to 2026-07-29 and
HTTP 404 for every other date tested, including the immediately preceding day
2026-06-29, and 2026-06-15, 2026-01-15, 2025-07-15, 2024-07-15, 2023-07-15,
2022-05-01 and 2021-01-15. Thirty files were retained and all thirty were taken.
The first of them, 2026-06-30, is the anchor already folded into the 1 July
complete file, so 29 days replay over that baseline and 29 days is the analysis
window.

That the complete file cannot substitute for the missing history is settled on
evidence, not assumed. Of 5,668,514 distinct BAG addressable-object keys across
6,185,693 rows, 5,609,679 carry exactly one certificate; ordering every same-class
same-address group by survey date yields 98 candidate consecutive pairs in the
entire file, of which 96 are same-day and exactly one falls in the 1 to 730 day
window this design needs. A register retaining supersessions would show millions.

## 2 What does not exist, and for whom

Dutch repeat-pair history before 2026-06-30 does not exist in any EP-Online
product. It cannot be bought, requested, exported or reconstructed, by us or by
anyone else, because the register does not hold it in any published form and
publishes no interface that would return it. This is a property of the register,
not a limitation of this study, and no amount of funding, institutional standing
or reviewer insistence changes it.

One heavier alternative exists and is recorded rather than taken. CBS holds
Energielabelcertificaten van woningen en niet-woningen as annual microdata
vintages, each selecting the most recent label as at 31 December of the reporting
year; stacking vintages would reconstruct multi-year repeat pairs directly. Access
is CBS remote-access microdata, which requires an institutional agreement and a
fee. It is a different data product answering a related question at annual
resolution, and it is not a route to the daily supersessions this design uses.

## 3 The daily capture, and what an extended-window replication will be worth

A daily capture began on 2026-07-30 and runs as a GitHub Actions job over
`_shared-infrastructure/code/capture_ep_online.py`. It writes every retained
mutation file to
`_shared-infrastructure/data/snapshots/ep_online/mutations/YYYY/YYYY-MM-DD.zip`
and appends the date, byte count, sha256 and retrieval timestamp to
`MANIFEST.jsonl` beside them. Files already held are never refetched and never
overwritten, the job backfills anything still retained if a day is missed, and it
exits non-zero when it can neither fetch nor verify anything. Its first run took
all thirty retained files, 2026-06-30 to 2026-07-29, 7,572,190 bytes in total.

The archive therefore only grows, and the growth rate is computed rather than
guessed. Over the 29 replayed days the archive holds 7,130,522 bytes, a mean of
245,880 bytes or 240.1 KB per day; over all thirty files held the mean is 252,406
bytes or 246.5 KB per day. At that rate the archive accrues roughly 86 to 88 MB a
year. The pair yield per captured day, measured on the published window, is:

| quantity | per captured day | annualised |
|---|---:|---:|
| archive bytes | 245,880 | about 86 MB |
| supersession pairs | 1,423.7 | about 520,000 |
| pairs with two valid bands and dates | 1,366.0 | about 499,000 |
| short-interval pairs, 1 to 730 days | 117.9 | about 43,000 |
| within-method pairs | 23.3 | about 8,500 |
| characteristics-identical pairs (the headline rung) | 15.3 | about 5,600 |

Two things follow, and it is worth being exact about which is which. The Dutch
supersession flow is large, on the order of half a million pairs a year. The
headline rung is not: the short-interval, within-method, characteristics-identical
restriction is severe in the Netherlands, and it leaves about fifteen pairs a
captured day. An extended-window replication therefore becomes possible over time
rather than immediately. A year of capture would take the headline population from
443 pairs to roughly six thousand, which is the point at which the Dutch leg stops
being a single-window measurement and starts being able to carry a Wilson interval
worth quoting and a between-month variance component of its own.

Anyone who starts a capture today accumulates the same panel from their own start
date forward. Nobody can recover a day that was not captured before the register
discarded it.

## 4 Rebuilding the panel: nl_build_pairs.py

`code/nl_build_pairs.py` rebuilds the Dutch panel from the capture archive for any
date range and any complete-file baseline. It reads the captured zips from the
shared snapshots directory rather than from this paper's `data/raw`, verifies every
file it uses against the capture manifest's sha256 and stops if any disagrees,
replays them against the baseline, and writes the same-dwelling repeat-pair panel
plus the restriction ladder with counts, disagreement rates and Wilson 95 per cent
intervals at every rung.

    python code/nl_build_pairs.py --verify
    python code/nl_build_pairs.py --from 2026-07-01 --to 2026-12-31

It is SEED=0 and deterministic, and is a pure function of the archive zips and the
baseline file. It reads the EP-Online API key only if it has to fetch a missing
baseline, from `EP_ONLINE_KEY` or `.secrets/ep_online_key`; the key is never
printed, never written to any output and appears in no script.

Three properties of the rebuild are load-bearing and are enforced in code.

Baseline alignment. The complete file's second metadata line carries the last
mutation sequence number already folded into it. Every event at or below that
high-water mark is dropped before replay, because replaying records the baseline
has already absorbed re-adds certificates it already holds and manufactures
self-pairs that are agreements by construction. The filter is applied whatever date
range is asked for, so a range that includes the anchor day gives exactly the same
answer as one that does not, which is verified in section 5.

Baseline continuity. Replay is sequential, so the incumbent certificate of a
supersession is whatever the evolving state holds at that moment. A window later
than the baseline must be replayed from the baseline forward, not from its own
first day, or the incumbent is stale and the panel is silently wrong rather than
merely short. The script refuses to run when sequence numbers are missing between
the baseline high-water mark and the first replayed event, and directs the user to
replay forward and slice the window afterwards from the panel's `mutatiedatum_2`
column, which dates each pair's second certificate.

Baseline availability. The register publishes only the current month's complete
file, so a historical baseline cannot be requested any more than historical
mutations can. The v20260701 baseline used here is held on disk with its sha256
recorded, and because replay carries the state forward, that one baseline plus a
continuous archive is sufficient for every future window. A gap in the capture
would break the chain, which is why the capture job alerts on failure.

## 5 Provenance of the published figures

Every published Dutch figure was rebuilt from the archive on 2026-07-30 and
reproduced exactly. Verified figure by figure: 41,288 supersession pairs; 129,908
mutation records; baseline high-water mark 19,743,253; zero sequence gaps; and all
six ladder rungs on pair count, dwelling count, disagreement rate and both Wilson
bounds. Thirty-four checked figures, no discrepancies.

| cut | pairs | dwellings | disagree | 95% CI |
|---|---:|---:|---:|---|
| all pairs with two valid bands and dates | 39,613 | 32,919 | 69.84% | 69.38 to 70.29 |
| short interval, 1 to 730 days | 3,418 | 3,109 | 67.32% | 65.73 to 68.87 |
| plus same building class | 3,401 | 3,092 | 67.19% | 65.59 to 68.74 |
| plus within method | 676 | 590 | 38.31% | 34.72 to 42.03 |
| plus characteristics identical (headline) | 443 | 403 | 27.54% | 23.59 to 31.88 |
| plus both certificates existing stock | 350 | 336 | 27.43% | 23.02 to 32.33 |

Rebuilding the range 2026-06-30 to 2026-07-29 instead, so that the anchor day is
included and the high-water-mark filter has 8,906 records to drop, returns the same
six rungs to the digit. The published figures do not depend on which end of the
retained set the rebuild is pointed at.

Baseline. `UK36-label-credit-gradient/data/raw/ep-online/v20260701_v4_csv.zip`,
231,152,689 bytes, sha256
`0b6bccd8f2bee37a6a4e3b15a1f08a429f82e1909166440e7f63cf49e334f63f`, header lines
`PublicatieDatum;01-07-2026` and `LaatstVerwerkteMutatievolgnummer;19743253`,
6,185,693 certificate rows. Stored once and hard-linked into the consuming
workspaces.

Mutation files. The 29 daily files below, read from
`_shared-infrastructure/data/snapshots/ep_online/mutations/2026/`, each verified
against `MANIFEST.jsonl` at rebuild time. Together they carry 129,908 records,
87,877 adds and 42,031 deletes, mutation sequence numbers 19,743,254 to 19,873,161
with zero gaps. They are byte-identical to the paper's original one-off pull in
`data/raw/ep-online-mutaties/`, which is what makes the archive a substitute for it
rather than a second sample.

| date | bytes | sha256 |
|---|---:|---|
| 2026-07-01 | 354,380 | 32102294542757cd78cdfb780c88d1e459ea9bad13ff2f43d53d2804cd559963 |
| 2026-07-02 | 308,634 | bdc685b5fe941c9c7426c27c03c4b4c0a90034eab1abfae9bcd79f5be2db1068 |
| 2026-07-03 | 335,990 | c7a4d5549262ee21c0f5d9b02493fb799e11c93d20820a333bf641bc6b6fa75b |
| 2026-07-04 | 25,926 | 39426812dbcb39aa666dd93d9af5f60ceef3a884638fc735a62fb7e3a4ea91fa |
| 2026-07-05 | 39,670 | d19d52f144557069968ab517665b2c32ae69db963b0a7c29f55de172ae2e8fe9 |
| 2026-07-06 | 352,610 | 017b5dafea3c9ed937dd0b8957b189ef304898c53fa7dcb64e5954d66969b510 |
| 2026-07-07 | 360,047 | 89e663a283c338a588985f21a20c211191ae83887881e41ac5567a0890beb494 |
| 2026-07-08 | 305,662 | 7d3f980a6f2c9eee9f7fa57b9d5bf6fbe99325a24b78cf8dcd7566acef4bfc78 |
| 2026-07-09 | 407,704 | a87d4e79c63cdfd0056e5985eceef63e01d23652224d917d98426948a479fce1 |
| 2026-07-10 | 263,240 | c15a1760c8493c7579c1aec24d474e1f83d55868e42ed730b734bcc5d54001d4 |
| 2026-07-11 | 34,917 | e3b1d9a536d1d2a9bdaae207e231facf4ff5fec75d76c57a1c6d2fd65b4f9813 |
| 2026-07-12 | 27,824 | 69d333a060fc9221a04fc1767a62af7f394514cd09bb5e0f77b37633b1fd1a89 |
| 2026-07-13 | 300,656 | 8de679f699fd49055cabbbee3f8258718ba116b4b19a91e44202953b543cfe84 |
| 2026-07-14 | 358,322 | 7e6fce77504e0714b61155feff9929e78c0fa69074cddce0f3768ed7eed58687 |
| 2026-07-15 | 311,469 | 7ec8de78a8ff23aee3765f125771e9a36eadabde9afab44d2649a8c8651cbc20 |
| 2026-07-16 | 378,603 | e19cd771eee2de6977d41291ec7b90af015410d6d33f55319dd703731514e0e5 |
| 2026-07-17 | 343,404 | a826c677e5cdb3d3f8e3d3e350bae6f6e4b9d7ee675f7e3bd992786ea1902a8d |
| 2026-07-18 | 33,255 | 26c3e315abb1bbd3323681e2ad1ff95021d707c795d743c5a6e3b92ae42f187b |
| 2026-07-19 | 40,816 | d0e5b397dcf5ded26f1b94fa410cefc0e54fb6aae1d110202d8e109b4cd944af |
| 2026-07-20 | 283,759 | 5c7bcb0fb67a18192853443bc154a243ea233fcd95536bf11349ee52978bcf02 |
| 2026-07-21 | 363,442 | f192b5fe7244db59fdef4964ddebc461fc471717c25df61b63ad3285b399d160 |
| 2026-07-22 | 334,751 | cbe01967f7a1178aed0d348c86e6411293eb11523e42ad4f5137598958d5a633 |
| 2026-07-23 | 318,262 | 5f967b2faf99de04de76e7de36e1982f17f487393d3d98f499d9c3bd2e07de42 |
| 2026-07-24 | 298,624 | 607e5bc6b852d43f4f82ea813aa53322e82d0b6b13a294fa06752dd064ce350e |
| 2026-07-25 | 24,681 | 1145dca8ef96d409b405c9c40df6f404c5d9f24bf546b45a34e3f39230f3add4 |
| 2026-07-26 | 28,831 | f3e953b281364944d426f15ec744896221c8da737a9faa26a9cdb0670fef5442 |
| 2026-07-27 | 260,117 | 7912c3cb76837c2c160442feb21036897614fe0560a5ec36b2fb151b7c8d37d9 |
| 2026-07-28 | 308,939 | c0b0bfb017d3faecce752ed193f9c2f68ae6ec2787687e0b78399accb64f5cdb |
| 2026-07-29 | 325,987 | 578ccb75240ce36eb58026eaf4a84350109ad5fa75867a6195adabe694c506ea |

The anchor file 2026-06-30, 441,668 bytes, sha256
`9719bfd6c61ca20df6afd24e25b1b3ef8432ffe1da9eee9eb36d411a7bb76e49`, is held in the
archive and is not replayed, for the reason in section 4.

Outputs. `results/nl_build_pairs.json` carries the full rebuild record including
every sha256 above, the baseline header lines, the ladder and the per-day accrual;
`data/processed/nl_repeat_pairs_2026-07-01_2026-07-29.csv` is the 41,288-pair
panel. The original one-off build remains at `code/09_nl_mutation_pairs.py` and
`results/nl_mutation_pairs.json` and is unchanged.

## 6 The superseded pre-correction figures

An earlier run replayed the retained anchor file over a baseline that had already
absorbed it. It reported 45,837 supersession pairs, a ladder of 3,458
short-interval pairs at 67.26 per cent, 703 within-method at 38.83 per cent and 458
characteristics-identical at 27.73 per cent with a Wilson interval of 23.83 to
32.00. Those figures are superseded and appear nowhere in the paper's results. They
survive in `results/nl_mutation_pairs.json` under
`anchor_contamination_diagnostic`, and `nl_build_pairs.py --replay-all --verify`
reproduces all of them exactly from the archive, because the failure mode is
generic to any replay of a change feed against a snapshot and the size of the error
belongs on the record. The contamination inflated the pair count by 4,549 and
depressed the all-pairs disagreement rate from 69.84 to 63.19 per cent, because the
spurious pairs were agreements by construction, while moving the
characteristics-identical headline by 0.19 of a percentage point. Anyone
encountering these numbers in a working note or an earlier draft should read them
as the diagnostic and not as a result.

Note for the record: `_shared-infrastructure/docs/EP-ONLINE-ACCESS.md` sections 7
and 9 still quote the pre-correction ladder and should be corrected to the figures
in section 5 above.

## 7 The two carried caveats

Inflow, not stock, and length-biased. A Dutch pair enters the panel because its
second certificate was registered inside the window; its first certificate is
whatever the register held for that dwelling immediately before. The window is
therefore an inflow sample of supersessions, not a stock sample of accumulated
repeat pairs, and it is length-biased relative to a stock sample: a dwelling
re-certified often is more likely to have a supersession land inside any given 29
days than one re-certified rarely. England and Wales and France publish, or can be
made to yield, the whole accumulated stock, so setting a Dutch inflow rate beside
an English stock rate would compare two different quantities. That is why the
comparison is computed on a matched one-month-inflow basis in
`code/10_matched_inflow.py`: the England and Wales and French equivalents are the
consecutive pairs whose second certificate is lodged inside one calendar month,
which have the same structure rung for rung, and the matched figure is the newest
complete month, which is the position the Dutch window occupies in its own
register. On that basis England and Wales gives 49.88 per cent on 832 pairs, France
31.38 per cent on 1,192 and the Netherlands 27.54 per cent on 443, against stock
figures of 31.47 and 17.41 per cent where a stock exists. The basis moves the
England and Wales figure by 18.41 percentage points and France by 13.96, and it
reverses the ordering of the three registers, so the matched basis is not a  [WITHDRAWN 2026-08-12 after the protocol-v2 run; not licensed, do not reinstate]
refinement but the only comparison that means anything. The same exercise measures
what one window is worth: across 144 England and Wales months the between-month
variance component gives a design effect of 63.5 and an interval inflation of 7.97,
and in France 35.8 and 5.98. The Dutch Wilson interval of 23.59 to 31.88 per cent
is a within-window binomial interval and is quoted as such throughout; what one
Dutch month establishes about the Dutch register in general is considerably weaker
than that interval alone suggests.

The within-method restriction is stricter in the Netherlands than elsewhere. NTA
8800 is re-released annually, so requiring an identical Berekeningstype means
requiring the same annual release, and it cuts the short-interval sample from 3,401
pairs to 676, a loss of 80 per cent that neither of the other registers suffers.
The looser variant, both certificates under any NTA 8800 release with
characteristics held identical, retains 1,108 pairs and disagrees at 54.24 per cent
with a Wilson interval of 51.30 to 57.16, against 27.54 per cent within a single
release. The Dutch headline is therefore computed on a smaller and more tightly
restricted population than the English or French headline, and the Dutch and
foreign levels are not exactly comparable for that reason as well as for the
characteristics available to each restriction. Crossing an annual release boundary  [WITHDRAWN 2026-08-12 after the protocol-v2 run; not licensed, do not reinstate]
roughly doubles the probability that an unchanged dwelling changes letter, which is
reported as a finding in its own right rather than only as a caveat.

## 8 Licence

data.overheid.nl records the EP-Online webservice under "Geen open licentie", no
open licence. The files are freely downloadable to any holder of a free personal
key but are not released under CC0 or CC BY. The captured archive is therefore held
locally and is never committed or redistributed; only aggregates and derived
statistics are published. A replicator obtains their own free key from
https://apikey.ep-online.nl/ and runs the same capture. The England and Wales leg
is Open Government Licence and the French leg is Licence Ouverte / Etalab 2.0, both
redistributable; the Dutch leg is not on the same footing and the paper says so.
