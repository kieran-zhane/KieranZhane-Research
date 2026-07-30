# UK33 reference verification

Scope: all 33 numbered references in `manuscript/MANUSCRIPT.md`. Each was checked against a primary source: publisher page, DOI resolver (via Crossref API and/or publisher landing page), official statistics release, official gazette/regulator page, or the non-English source of record itself (read directly from the project's own archived copy in `data/raw/` where the manuscript documents it was captured from an Internet Archive snapshot). No citation was invented or "corrected" without being able to point at the confirming source; nothing is marked verified on the strength of plausibility alone.

Method notes:
- DOIs [1], [5], [7], [9], [17]–[23], [33] were resolved via `https://api.crossref.org/works/<doi>` and cross-checked against the publisher landing page where the API redirect worked.
- The two ACER/CEER Market Monitoring Reports [2], [16] and the BNetzA Monitoringbericht [13] were downloaded in full and their embedded PDF titles/authorship metadata read directly (`pypdf`), since the files are too large for the web-fetch tool's 10 MB cap.
- The CNMC informe [27] was checked the same way, against the copy already on file in `data/raw/cnmc_minorista_2021_informe.pdf`.
- The Legifrance arrêté [29] and the European Commission parliamentary answer [3] were checked against the project's own archived Wayback Machine snapshots in `data/raw/sources/`, which is the same access route the manuscript itself documents (Section 3.1) and therefore the correct source of record.
- Reference [6] is a self-citation to an antecedent, unpublished working paper in the same research programme (workspace `05-paper-workspaces/UK02-supplier-failure/`). It has no DOI or external index entry to check it against, so it was cross-checked directly against that paper's own manuscript and RESULTS.md for title, date range and the hazard-ratio figures quoted from it.
- Organisational primary sources cited in aggregate (ACM [10], ERU [11], BOE [12], CRE [14], VREG/VRT [15], Verbraucherhilfe/DealDoktor [28], Test Achats [30], Ember [31], SMARD [32]) were checked by confirming (a) the organisation and page exist and publish what the reference claims, and (b) the project's own `data/raw/MANIFEST.md`, which records byte counts and sha256 hashes for the actual files pulled, is consistent with the reference. These are collective citations to a class of regulator/gazette records rather than a single titled document, which is the convention the manuscript itself states in Section 3.1.

## Result

33 references checked. 27 verified as printed. 6 required a correction, all applied directly to the manuscript's reference list (nothing else in the manuscript was touched). No reference was left unverifiable/UNVERIFIED — every one resolved to a primary source, including the two that needed an Internet Archive route and the one self-citation.

## Corrections applied

**[2] ACER/CEER 2022 Market Monitoring Report — title corrected.**
The manuscript's reference paraphrased the title as "2022 Market Monitoring Report: Energy Retail and Consumer Protection Volume, monitoring the retail markets in 2021." The document's own cover page and PDF metadata (`data/raw` copy, and confirmed against the ACER-hosted PDF) give the title as:
"Annual Report on the Results of Monitoring the Internal Electricity and Natural Gas Markets in 2021 — Energy Retail and Consumer Protection Volume" (ACER/CEER, October 2022).
Corrected to use the actual title, publisher and month.

**[3] European Commission parliamentary answer E-000053/2022 — date corrected.**
The manuscript cited the date as "15 March 2022." That is the date the Internet Archive captured the page, not the date of the Commission's answer. The archived document itself (`data/raw/sources/ec_E-000053-2022_asw_wb.html`) states: "17 February 2022 ... Answer given by Ms Simson on behalf of the European Commission ... Last updated: 18 February 2022." Corrected to 17 February 2022 (the date the answer was given, per the document's own header), and the Wayback capture timestamp is no longer conflated with the answer date.

**[4] Regulation (EU) 2024/1747 — Official Journal date corrected.**
The manuscript gave the OJ date as "26 July 2024." EUR-Lex's own ELI record for this regulation (`eur-lex.europa.eu/eli/reg/2024/1747/oj`) gives "OJ L, 2024/1747, 26.6.2024" — 26 June 2024, one month earlier than cited. Corrected.

**[6] Zhane (2026), antecedent GB census paper — census date range corrected.**
The manuscript's reference described the antecedent paper's subject as "the Great Britain census, 1999-2025." The antecedent paper's own title and its census (checked directly in `05-paper-workspaces/UK02-supplier-failure/manuscript/MANUSCRIPT.md` and `RESULTS.md`) is "...a Verified Census of 56 Failures, 2016–2025," and the failure-event date range used throughout is 2016-11-26 to 2025-11-05 — which is also what UK33's own Table 1 states for this same source. "1999-2025" does not match the antecedent paper under any reading found; corrected to "2016-2025" for internal consistency with UK33's own Table 1 and with the antecedent paper's actual scope. (The hazard-ratio figures quoted from this source in Section 6.2 — 1.665 to 1.679, p < 0.001, and cap-residual HR 0.90, 95% CI 0.51–1.57, p = 0.70 — were checked against the antecedent paper's RESULTS.md/MANUSCRIPT.md and are correct as quoted; no change needed there.)

**[27] CNMC informe de supervisión — year and title corrected.**
The manuscript cited this as a 2022 report titled "Informe de supervision del mercado minorista de electricidad, ano 2021." The document on file (`data/raw/cnmc_minorista_2021_informe.pdf`, expediente IS/DE/027/22) is dated 11 May 2023 and its cover page gives the title as "Informe de supervisión de los mercados minoristas de gas y electricidad. Año 2021 y avance 2022" — plural "mercados," covering gas and electricity jointly, and including a preliminary 2022 look. Corrected the year to 2023 and the title to match the document exactly. The expediente number IS/DE/027/22 was already correct.

**[29] Arrêté du 2 décembre 2021 (Hydroption SAS) — title corrected.**
The manuscript paraphrased the arrêté's title as "portant retrait de l'autorisation de fourniture d'électricité." The archived Légifrance page actually captured for this paper (`data/raw/sources/legifrance_jorf_hydroption_retrait_wb.html`) gives the official title as "Arrêté du 2 décembre 2021 retirant une autorisation d'exercer l'activité d'achat d'électricité pour revente aux clients finals et aux gestionnaires de réseaux pour leurs pertes." Corrected to the verbatim official title. The JORF number (0284), date (7 December 2021) and NOR (TRER2136208A) were already correct and needed no change.

## Verified without correction (27)

[1] Guan et al. (2023), Nature Energy 8(3), 304-316, DOI 10.1038/s41560-023-01209-8 — full 12-author list confirmed via Crossref.
[5] Fabra (2023), Energy Economics 126, 106963, DOI 10.1016/j.eneco.2023.106963.
[7] Flottmann, Simshauser, Wild, Todorova (2025), Energy Economics 148, 108676, DOI 10.1016/j.eneco.2025.108676.
[8] National Audit Office (2022), "The energy supplier market," HC 68, Session 2022-23, 22 June 2022 — confirmed on nao.org.uk.
[9] de Almeida, Esposito, van Zeben (2022), Energy Policy 165, 112892, DOI 10.1016/j.enpol.2022.112892.
[10] ACM register and licence-withdrawal decisions — acm.nl page confirmed as the licence-holder/withdrawal portal.
[11] ERU ceased-supplier records — eru.gov.cz confirmed as the Czech Energy Regulatory Office.
[12] BOE disqualification/customer-transfer orders — boe.es confirmed as the Spanish official gazette.
[13] Bundesnetzagentur und Bundeskartellamt, Monitoringbericht 2022 — PDF confirmed as a joint Bundesnetzagentur/Bundeskartellamt publication (title page and imprint both name both agencies).
[14] CRE observatoire and deliberations 2021-315 (14 Oct 2021) and 2022-211 (21 Jul 2022) — both deliberation PDFs on file confirmed under those exact numbers and dates; observatoire PDF confirmed as "Observatoire 4e trimestre 2021 (données au 31/12/2021)."
[15] VREG and VRT NWS, Vlaamse Energieleverancier and Watz events — both organisations' archived pages on file corroborate both events; vreg.be itself could not be reached live from this network (connection refused), which independently corroborates the manuscript's own stated access constraint in Section 3.1.
[16] ACER/CEER (2023), "Energy Retail and Consumer Protection 2023 Market Monitoring Report," September 2023 — exact title match confirmed from the PDF's own metadata.
[17] van 't Hoft (2025), in Roggenkamp & Banet (eds.), European Energy Law Report XV, pp. 113-138, Intersentia, DOI 10.1017/9781839704635.007 — exact match.
[18] Haverbeke & Baclin (2025), same volume, pp. 139-160, DOI 10.1017/9781839704635.008 — exact match.
[19] Littlechild (2021), Economic Affairs 41(3), 391-415, DOI 10.1111/ecaf.12498.
[20] Simshauser (2018), Energy Economics 75, 54-70, DOI 10.1016/j.eneco.2018.08.007.
[21] Lueken genannt Klassen (2026), Renewable and Sustainable Energy Reviews 226, 116155, DOI 10.1016/j.rser.2025.116155 — confirmed 2026 publication year and article number via Crossref.
[22] Klopcic, Hojnik, Bojnec (2022), The Electricity Journal 35(3), 107092, DOI 10.1016/j.tej.2022.107092.
[23] Bolton (2026), Oxford Open Energy 5, oiag002, DOI 10.1093/ooenergy/oiag002.
[24] Sgaravatti, Tagliapietra, Trasi, Zachmann, Bruegel dataset, DOI 10.64153/LQHK8283 — authors, DOI and "version of 26 June 2023" all confirmed on the Bruegel page. Note for the record: the Bruegel page's own "recommended citation" blurb gives a different title ("National policies to shield consumers from rising energy prices") than the page's current heading ("National fiscal policy responses to the energy crisis"), which is what UK33 cites; this is an inconsistency on Bruegel's own site between an old citation string and the current page title, not an error in UK33's reference.
[25] European Central Bank, euro FX reference rates — series code EXR/M.GBP.EUR.SP00.A matches exactly what the project's own manifest records was pulled.
[26] Ofgem data portal — confirmed to host wholesale market indicators; page reachable.
[28] Verbraucherhilfe-Stromanbieter and DealDoktor press pages — both confirmed live and on-topic (13-supplier German insolvency/balancing-group-termination list, including Neckermann Strom, Otima, Lition, etc., matching Appendix A's named list).
[30] Test Achats/Test Aankoop press release, 21 December 2021 — confirmed live; explicitly names Energy2Business, Vlaamse Energieleverancier and Watz.
[31] Ember, European Wholesale Electricity Price Data — confirmed via project manifest (direct CSV pulled from Ember's public storage bucket, CC BY 4.0); the ember-energy.org landing page itself blocked automated fetches (403) during this check but is otherwise the correct citation target.
[32] Bundesnetzagentur, SMARD — confirmed live; page identifies Bundesnetzagentur as publisher and lists day-ahead wholesale price data.
[33] Kendall (1938), Biometrika 30(1-2), 81-93, DOI 10.1093/biomet/30.1-2.81 — exact match.

## In-text author names

The manuscript body does not name any cited author in running prose (all citations are by bracketed number only; the only proper name appearing in prose is "Kendall," correctly used for the rank-correlation statistic and matching reference [33]). No in-text author-name corrections were needed.
