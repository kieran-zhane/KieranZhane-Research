# EP-Online access: endpoints, authentication, contents, and what each dataset can and cannot serve

Written 2026-07-30 after the user obtained an EP-Online API key. Everything below
was verified live against the register on that date. EP-Online is the Dutch
national register of energy labels and energy-performance certificates for
dwellings, non-residential buildings, houseboats and mobile homes, operated by
the Rijksdienst voor Ondernemend Nederland (RVO) for the Ministry of the
Interior. Only labels registered here are legally valid.

## 1. Working endpoints

An earlier agent recorded epbdwebservices.rvo.nl as the API host. That name no
longer resolves and must not be used. It survives only as the address printed in
RVO's own January 2025 manual for requesting a key, and even RVO's public-data
page now points key requests at apikey.ep-online.nl instead.

| Purpose | URL | Auth |
|---|---|---|
| API base | https://public.ep-online.nl/api/v5 | Authorization header |
| Machine-readable API description | https://public.ep-online.nl/swagger/v5/swagger.json | none |
| Human Swagger UI | https://public.ep-online.nl/swagger | none |
| Liveness check | https://public.ep-online.nl/api/v5/Ping | none, returns text Pong |
| Latest complete file | https://public.ep-online.nl/api/v5/Mutatiebestand/DownloadInfo?fileType={csv,xml,xlsx}&xmlVersion=4 | required |
| Daily mutation file | https://public.ep-online.nl/api/v5/Mutatiebestand/DownloadInfo/{YYYY-MM-DD} | required |
| Label for one address | https://public.ep-online.nl/api/v5/PandEnergielabel/Adres?postcode=&huisnummer=&huisletter=&huisnummertoevoeging=&detailaanduiding= | required |
| Label for one BAG object | https://public.ep-online.nl/api/v5/PandEnergielabel/AdresseerbaarObject/{id} | required |
| Key self-service, production | https://apikey.ep-online.nl/ | n/a |
| Key self-service, pre-production | https://apikey-preprod.ep-online.nl/ | n/a |
| Manual (18 pages, Dutch, includes the XSD and the field glossary) | https://www.rvo.nl/sites/default/files/2025-02/handleiding-ep-online-opvragen-van-bestanden.pdf | none |
| Manual download page | https://www.rvo.nl/onderwerpen/wetten-en-regels-gebouwen/ep-online | none |
| Browser download page for the same files | https://www.ep-online.nl/PublicData | key pasted into a form |

## 2. Authentication

The Swagger document declares a single security scheme:

    "api_key": {"type": "apiKey", "name": "Authorization", "in": "header"}

The raw key is placed in the Authorization request header with no scheme prefix.
It is not a Bearer token, not Basic, and not a query parameter. The key is issued
once, is not emailed, takes about five minutes to become usable after issue, and
expires only after a year of disuse.

In this repository the key lives at .secrets/ep_online_key, which is gitignored,
and is read at call time by _shared-infrastructure/code/ep_online_client.py. No
script contains the key as a literal and no output prints it. The signed
downloadUrl returned by DownloadInfo carries its own short-lived token, valid for
about a day, and is not the key; it is still redacted from logs as a matter of
routine.

Verified status codes on 2026-07-30: Ping 200 without a key; DownloadInfo 401
without a key, 200 with it, for all three file types; DownloadInfo/{date} 200 for
a retained date and 404 for any other.

## 3. What the register actually publishes

There are three products, no more.

Complete file (totaalbestand). Generated on the first day of each month at about
03:00, in CSV, XML and XLSX, each zipped. The July 2026 CSV variant is
231,152,689 bytes zipped and 1,576,946,838 bytes as a single semicolon-delimited
CSV of 6,185,693 certificate rows in 42 columns, preceded by two metadata lines
carrying the publication date and the last processed mutation sequence number.
The manual is explicit about the contents: for every registered building the file
holds the most recent energy label or EI certificate, and nothing else.

Daily mutation files (mutatiebestanden). Generated daily at about 03:30, XML
only, zipped, roughly 25 to 440 KB each. Each record carries a mutation sequence
number and a control code: 1 adds a certificate and carries its full payload, 2
removes a certificate and carries only the address or project identifiers, with
no label, no dates and no characteristics. Records must be processed in sequence
order; a gap means a missed file.

Per-address lookup. Returns the single most recently registered label for one
address or one BAG addressable object. No history.

## 4. The retention window, measured

The daily mutation feed is not an archive. Probing DownloadInfo/{date} day by day
on 2026-07-30 returned HTTP 200 for exactly the dates 2026-06-30 to 2026-07-29
and HTTP 404 for every other date tested, including 2026-06-29, 2026-06-15,
2026-01-15, 2025-07-15, 2024-07-15, 2023-07-15, 2022-05-01 and 2021-01-15. The
retained set is therefore one monthly cycle: the last mutation file of the
previous month, which is the anchor matching the complete file's last processed
sequence number, plus every daily file of the current month up to yesterday.
Thirty files were available and all thirty were retrieved; their sequence numbers
run from 19,734,348 to 19,873,161 with zero gaps.

Nothing older can be requested. There is no historical archive endpoint, no date
range parameter, and no older complete file.

## 5. Contents, field by field

The 42 columns of the complete file, with the English reading used across the
three papers. The Dutch glossary is Bijlage 2 of the RVO manual.

| Dutch field | English |
|---|---|
| Registratiedatum | date the certificate was registered |
| Opnamedatum | date of the survey on which the certificate is based |
| GeldigTot | valid until, being the survey date plus ten years |
| Certificaathouder | certificate holder, the registering assessor firm |
| SoortOpname | survey type: Basisopname basic, Detailopname detailed |
| Status | registration trigger: Vergunningsaanvraag permit application, Oplevering completion, Bestaand existing stock |
| Berekeningstype | calculation method and release used |
| OpBasisVanReferentiegebouw | derived from a reference building, yes or no |
| Gebouwklasse | building class: W dwelling, U non-residential |
| Gebouwtype | building type, for example detached house, terraced house, flat, houseboat |
| Gebouwsubtype | position within the block, for example corner or roof, middle |
| SBICode | industrial classification code, populated only on non-NTA 8800 surveys |
| Postcode | six-character postcode |
| Huisnummer | house number |
| Huisletter | house letter |
| Huisnummertoevoeging | house-number suffix |
| Detailaanduiding | additional identifying detail for the building |
| BAGVerblijfsobjectID | BAG addressable-object identifier for a dwelling unit |
| BAGLigplaatsID | BAG mooring identifier for a houseboat |
| BAGStandplaatsID | BAG pitch identifier for a mobile home |
| BAGPandIDs | BAG building identifiers |
| Projectnaam | project name, permit-stage registrations only |
| Projectobject | project object description, permit-stage registrations only |
| Bouwjaar | construction year |
| GebruiksoppervlakteThermischeZone | usable floor area of the thermal zone, square metres |
| Compactheid | compactness, envelope area against floor area |
| Energieklasse | energy label class, A+++++ to G |
| EnergieIndex | energy index, the pre-NTA 8800 performance index, not issued under NTA 8800 |
| EnergieIndexEMGForfaitair | energy index using EMG default values |
| Energiebehoefte | energy demand indicator EP1 and BENG1, kWh per square metre per year |
| PrimaireFossieleEnergie | primary fossil energy use EP2 and BENG2, kWh per square metre per year |
| PrimaireFossieleEnergieEMGForfaitair | primary fossil energy, EMG default value |
| AandeelHernieuwbareEnergie | share of renewable energy EP3 and BENG3, per cent |
| AandeelHernieuwbareEnergieEMGForfaitair | renewable share, EMG default value |
| Temperatuuroverschrijding | risk of summer overheating, the July temperature-exceedance indicator |
| Warmtebehoefte | heat demand, kWh per square metre per year |
| EisEnergiebehoefte | BENG1 requirement |
| EisPrimaireFossieleEnergie | BENG2 requirement |
| EisAandeelHernieuwbareEnergie | BENG3 requirement |
| EisTemperatuuroverschrijding | summer-overheating requirement, new build only |
| BerekendeCO2Emissie | calculated carbon dioxide emissions |
| BerekendeEnergieverbruik | calculated energy use |

Mutation XML adds four elements of its own: Mutatiedatum the file date,
Mutatievolgnummer the sequence number, Stuurcode the control code, and
Pandcertificaat wrapping the payload. Two field names differ from the CSV
spelling: Soort_opname and Gebruiksoppervlakte_thermische_zone. The XML writes
decimals with a point, the CSV with a comma; any join across the two must
normalise.

Value conventions worth recording: dates are YYYYMMDD strings; Energieklasse
reaches A++++ for dwellings and A+++++ for non-residential buildings;
Pand_energielabel_is_prive marks private records, which are excluded from the
public files altogether.

## 6. Licence

data.overheid.nl records the EP-Online webservice under "Geen open licentie", no
open licence. The files are freely downloadable to any holder of a free key, but
they are not released under an open licence such as CC0 or CC BY. Treat them as
the Freddie payloads are treated: analyse freely, publish aggregates and derived
statistics, never commit or redistribute the rows. The paths used here are
already covered by the repository's data/raw and data/processed ignore rules.

## 7. Which paper each dataset serves

UK-35 test-retest. The complete file cannot serve this design and the reason is
now settled on evidence; see section 8. The mutation feed can, by replay against
the complete file, and does: 41,288 same-dwelling supersession pairs were
reconstructed for the 29-day window 1 to 29 July 2026, of which 443 survive the
paper's short-interval, within-method, characteristics-identical restriction, at
a band-disagreement rate of 27.54 per cent (Wilson 95 per cent interval 23.59 to
31.88). On the STOCK basis that sits between the England and Wales figure of 24.8
to 31.5 per cent and the French figure of 17.4 to 23.4 per cent, but that
comparison is not like for like and should not be quoted: the Dutch figure comes
from a single 29-day inflow window, and on the matched one-month-inflow basis the
ordering is England and Wales 44.67 per cent, France 28.90 per cent, Netherlands
27.43 per cent, so the Netherlands is the LOWEST of the three rather than the
middle. See UK-35 section 5 for the design-effect calculation that governs this:
a one-month window carries a design effect of 63.5 in England and Wales and 35.8
in France, inflating the interval roughly eightfold and sixfold respectively, so
the Dutch Wilson interval materially understates uncertainty about the Dutch
register. Code:
UK35-epc-test-retest/code/09_nl_mutation_pairs.py, with an archive-based rebuild
route at code/nl_build_pairs.py; results in results/nl_mutation_pairs.json and
the pair panel in data/processed/nl_repeat_pairs_202607.csv.

CORRECTION, recorded because these figures circulated before the paper was
finalised. An earlier pass of this document quoted 45,837 pairs and a
characteristics-identical rate of 27.73 per cent (interval 23.83 to 32.00). Those
are the PRE-CORRECTION ladder and are retracted. They came from replaying the
2026-06-30 anchor file over a baseline that had already absorbed it, which
manufactures 4,549 spurious self-pairs that are agreements by construction. The
paper retracts them explicitly in RESULTS.md Finding 7 and manuscript section
5.8, and retains them only as a labelled contamination diagnostic under
anchor_contamination_diagnostic in results/nl_mutation_pairs.json. Both ladders
reproduce exactly from the archive, the corrected one by default and the
superseded one under the --replay-all flag, so the discrepancy is one of
construction rather than of data. Anyone citing a Dutch figure should take it
from the paper, not from an earlier draft of this document.

UK-36 label and credit gradient. The complete file gives the area label
distribution at the finest geography the register supports. Certificates carry a
six-character postcode and a BAG object identifier whose first four digits are
the CBS gemeente code of the municipality of first registration, so the label
side is available at PC6, at PC4 (4,067 districts) and at gemeente (463 prefixes,
which include all 342 municipalities live on 1 January 2026 plus 121 pre-merger
codes carrying 8.78 per cent of certificates). The national share of dwelling
certificates rated E or worse is 10.40 per cent, with a gemeente interdecile
range of 4.99 to 17.53 per cent, so the exposure has real spread. Joined to the
open WSNP outcome, CBS 84924NED, 414 of 463 label codes match, covering 98.0 per
cent of certificates and 98.5 to 99.0 per cent of WSNP entries in every year from
2015 to 2024. Code: UK36-label-credit-gradient/code/08_nl_ep_online_labels.py.

UK-39 field birthdays. The complete file dates the NTA 8800 method switch
exactly. Ten fields go from zero population to 77.73 per cent in the single month
2021-01, having been absent from every earlier month: SoortOpname, Status,
BAGPandIDs, GebruiksoppervlakteThermischeZone, Compactheid, Energiebehoefte,
PrimaireFossieleEnergie, AandeelHernieuwbareEnergie, Temperatuuroverschrijding
and Warmtebehoefte. Two fields die at the same event, EnergieIndex and
EnergieIndexEMGForfaitair, falling from 49.13 per cent before to 0.04 per cent
after, with their largest month-on-month fall at 2021-02 because January 2021
still carried a tail of old-method registrations. Berekeningstype confirms the
switch independently: every registration up to 2020 uses one of the older Dutch
methods, every registration from 2021 uses an NTA 8800 release. Code:
UK39-field-birthdays/code/11_nl_ep_online_field_matrix.py.

## 8. The superseded-label question, settled

Two independent lines of evidence agree that the complete file holds no
superseded certificates.

Documentary. Section 3.1 of the RVO manual states that for all registered
buildings the most recent energy label or EI certificate is included in the
complete file. data.overheid.nl describes the product as current registered
labels with no mention of historical or superseded ones.

Empirical, from the file itself. Of 5,668,514 distinct BAG addressable-object
keys across 6,185,693 rows, 5,609,679 carry exactly one certificate. The 58,835
keys carrying more than one are almost entirely not temporal repeats: 46,263
groups are new-build completion registrations, 4,723 mix a dwelling and a
non-residential certificate on one object, and 5,200 carry more than one distinct
address on one object. Ordering every same-class, same-address group by survey
date yields 98 candidate consecutive pairs in the whole file, of which 96 are
same-day and exactly one falls in the 1 to 730 day window the design needs. A
register that retained supersessions would show millions.

The consequence for the design is that the Dutch leg rests on the mutation feed,
not the complete file, and the mutation feed retains one month. Everything before
2026-06-30 is unrecoverable from this API. What is recoverable is the flow: each
monthly cycle yields on the order of 41,000 supersession pairs, about 1,424 per
captured day, so a daily cron started now accumulates a Dutch repeat-pair panel
at roughly half a million pairs a year, and the panel already computed for July
2026 is a real, publishable third register rather than a placeholder.

## 9. Remaining limitations

1. No history. The one-month mutation window is the binding constraint. Pairs
   before 2026-06-30 do not exist in any EP-Online product.
2. The July 2026 pair sample is an inflow sample, every supersession occurring
   in a 29-day window, not a stock sample of all historical repeats. It is
   length-biased towards frequently re-certified dwellings and must be described
   as such; the England and Wales comparison should be recomputed on the same
   one-month-inflow design as a like-for-like check.
3. Within-method is stricter in the Netherlands than elsewhere. NTA 8800 is
   re-released annually, so requiring an identical Berekeningstype cuts the
   short-interval, same-class sample from 3,401 pairs to 676. The looser variant,
   both certificates under any NTA 8800 release, leaves 1,108
   characteristics-identical pairs but disagrees at 54.24 per cent (Wilson 95 per
   cent interval 51.30 to 57.16), which is itself a finding: crossing an NTA 8800
   release boundary moves the letter far more often than staying inside one.
4. Deletion records are contentless. A stuurcode-2 record carries only the
   address, so the superseded label must come from the standing state. Replay
   without a complete-file baseline recovers nothing.
5. Gemeente vintage. The BAG prefix is the municipality of first registration,
   so 121 pre-merger codes carry 8.78 per cent of certificates. RESOLVED
   2026-07-30, but not by the route this document previously assumed. There is no
   CBS gemeente reclassification table in machine-readable open form: the OData
   catalogue returns one hit for "herindeling" (a 2000-2002 election table) and
   none for "Gemeentelijke indeling", and the "Gebieden in Nederland" series lists
   each year's live codes with amalgamation dates in free text but carries no
   old-code to new-code mapping. The earlier claim that the table "is open and
   small" was wrong and is withdrawn. UK-36 uses a register-internal rule instead
   (UK36-label-credit-gradient/code/10_nl_gemeente_vintage.py): a certificate on a
   live 2026 code is never moved, and one on a defunct code is assigned to the
   modal live code among the certificates sharing its four-digit postcode
   district. It resolves 484,315 of the 503,140 defunct-code certificates and
   leaves 18,825, or 0.33 per cent of all certificates, unassigned.
   WITHDRAWN 2026-08-12, recorded here rather than deleted: the reproduction-rate
   audit of that rule, which reported that against the 5,228,989 certificates whose
   gemeente is already known the rule reproduces it for 99.9977 per cent of them.
   Dutch PC4 districts nest inside municipalities almost everywhere and each audited
   certificate votes for its own answer, so the statistic measures the nesting of the
   geography on the population the rule never moves. See
   UK36-label-credit-gradient/attacks/ENVELOPE-CHECK.md; UK-36 now carries the
   live-codes-only exposure as a coordinate of its derived specification space
   instead.
6. Private records are excluded from the public files entirely, so the register
   is not a complete census of registered labels. RVO does not publish the
   suppressed count.
7. Heavier alternative route, not taken. CBS microdata holds
   Energielabelcertificaten van woningen en niet-woningen as annual vintages,
   each selecting the most recent label as at 31 December of the reporting year.
   Stacking vintages would reconstruct multi-year repeat pairs directly. Access
   is CBS remote-access microdata, which needs an institutional agreement and a
   fee, so it is a heavy user-side unblock rather than a free instant one, and it
   is recorded here only so the option is not lost.

## 10. Reproducing the pull

    python _shared-infrastructure/code/ep_online_fetch.py
    python _shared-infrastructure/code/ep_online_totaalbestand_scan.py
    python UK35-epc-test-retest/code/08_nl_totaalbestand_duplicates.py
    python UK35-epc-test-retest/code/09_nl_mutation_pairs.py
    python UK35-epc-test-retest/code/10_matched_inflow.py
    python UK36-label-credit-gradient/code/08_nl_ep_online_labels.py
    python UK36-label-credit-gradient/code/09_nl_cbs_covariates.py
    python UK36-label-credit-gradient/code/10_nl_gemeente_vintage.py
    python UK36-label-credit-gradient/code/11_nl_g2_leg.py
    python UK39-field-birthdays/code/11_nl_ep_online_field_matrix.py
    python UK39-field-birthdays/code/12_nl_break_battery.py

All six run on the shared venv, are SEED=0 and deterministic, and pace themselves
at 1.5 seconds between API calls with an identifying User-Agent. The fetch script
is idempotent: files already on disk are checksummed rather than re-downloaded.
The complete file is stored once and hard-linked into the three workspaces, so
the 228 MB retrieved occupies 228 MB rather than 686 MB.

There is also an offline rebuild route that does not touch the API at all.
UK35-epc-test-retest/code/nl_build_pairs.py rebuilds the Dutch panel from the
shared capture archive at
_shared-infrastructure/data/snapshots/ep_online/mutations/, for any date range
via --from and --to, replaying against the complete-file baseline given by
--baseline. It checksums every archive file against the capture manifest before
use and reports any requested day the archive does not hold. --verify checks the
rebuild against the published figures and exits non-zero on any mismatch, which
is what makes the Dutch leg reproducible from the archive rather than from a live
pull inside the one-month retention window:

    python UK35-epc-test-retest/code/nl_build_pairs.py --verify

The --replay-all flag reproduces the superseded pre-correction ladder described
in section 7 and is a diagnostic only; nothing in the paper uses it.
