# UK-42 raw data manifest

All files retrieved 2026-07-23. All sources are in English; no translation
mapping is required. sha256 values computed by code/00_stage0.py on the files
as stored and verified independently with shasum -a 256 on 2026-07-23. Total
stored: about 17.8 MB, far under the 2 GB cap.

## United States

1. LBNL_Ix_Queue_Data_File_thru2025.xlsx
   - Source: https://emp.lbl.gov/sites/default/files/2026-05/LBNL_Ix_Queue_Data_File_thru2025.xlsx
     (linked from https://emp.lbl.gov/queues, Queued Up 2026 edition; data file
     updated May 2026)
   - Bytes: 15,571,236
   - sha256: 794582d3281c6a305e9615fcfec3fae9dc85be2165216d33760b677e976a08b6
   - Licence: open publication of Lawrence Berkeley National Laboratory (public
     download, no registration); cite the Queued Up 2026 edition
   - Coverage: request-level interconnection queue records, about 38,200 rows,
     entering 2000 through end-2025, seven ISOs/RTOs plus 50 non-ISO utilities
     (about 98 percent of installed US capacity); codebook on sheet 04
   - Note on access route: the emp.lbl.gov HTML page is behind a Cloudflare
     check for non-browser clients; the page was read in a real browser pane
     and the file URL taken from the page's own attachment link, which serves
     the file directly. No wall or challenge was bypassed.

## Ireland (EirGrid, all from cms.eirgrid.ie, public downloads, no registration)

2. 2021-Batch-ECP-2.2-Results-Joint-SO-Publication_November-2021_Final.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/2021-Batch-(ECP-2.2)-Results-Joint-SO-Publication_November-2021_Final.pdf
   - Bytes: 193,685
   - sha256: 36406ffe7bda507667eabfeab7d795251d68c60e4fa4531b0176604e5101bf48
   - Coverage: initial Category A list, ECP-2.2 2021 batch (85 projects,
     stated total 2,897 MW), per-project facility, applicant, county,
     coordinates, generator type, MEC
3. 2021-Batch-ECP-2.2-Results-TSO-Publication_May-2022_Final.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/2021-Batch-(ECP-2.2)-Results-TSO-Publication_May-2022_Final.pdf
   - Bytes: 245,614
   - sha256: 169a964c85e43608108a8cba9d4769b4bed723838f756fdc73d41f644fbcba70
   - Coverage: ECP-2.2 TSO Category A leg baseline (28 projects with offer
     quarter, coordinates, MEC, assumed node, planning reference)
4. 2021-Batch-ECP-2.2-Results-TSO-Publication-October-2024.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/2021-Batch-ECP-2.2-Results-TSO-Publication-October-2024.pdf
   - Bytes: 309,039
   - sha256: 13038cbf933bc30eedf8d5e2cb62ba04c6bc996128bc18d177db59dc27d4f84d
   - Coverage: same 28-project TSO leg restated with an explicit per-project
     Status column (Contracted, Energised, Live, Removed, Lapsed)
5. 2022-Batch-ECP-2.3-Results-Joint-SO-Publication_June-2023_Final.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/2022-Batch-(ECP-2.3)-Results-Joint-SO-Publication_June-2023_Final.pdf
   - Bytes: 328,017
   - sha256: 72125952e6bb2092ee1b05330be0729b26583718ad4dac8a2f666923998b8fc5
   - Coverage: ECP-2.3 2022 batch results (Category A summary 61 projects,
     2,499.8 MW, plus further category lists)
6. 2024-Batch-ECP-2.5-Results-JSO-Publication-January-2025.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/2024-Batch-ECP-2.5-Results-JSO-Publication-January-2025.pdf
   - Bytes: 272,384
   - sha256: f88fe4d72aa097c7d583fb356e3cf14939c9d874c8dcfbbadc9d36b4960c2d6f
   - Coverage: ECP-2.5 2024 initial batch (65 projects, 4,509 MW, eastings and
     northings format with planning references)
7. 2024-Batch-ECP-2.5-ECP-2.5.1-Results-JSO-Publication-May-2025.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/2024-Batch-ECP-2.5-ECP-2.5.1-Results-JSO-Publication-May-2025.pdf
   - Bytes: 379,298
   - sha256: f0bc6ba3e6416b5085253f09865210614de202de9489dc2973f6db9d8f42bd5b
   - Coverage: ECP-2.5 and 2.5.1 final batch restatement, May 2025 (held for
     G1; not parsed at Stage-0)
8. TSO-Contracted-Non-Wind-Report-28-11-2025.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/TSO-Contracted-Non-Wind-Report-28-11-2025.pdf
   - Bytes: 320,055
   - sha256: 70ba22607c03d8876bc02646cecfcce6f78486656f31d212cac3882a6f42a926
   - Coverage: 106 contracted non-wind TSO generators as of 28 Nov 2025, with
     TSO ref, node, processing batch (ECP-1 through ECP-2.5 and others), type,
     MEC and signed date
9. TSO-Contracted-Wind-Report-28-11-2025.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/TSO-Contracted-Wind-Report-28-11-2025.pdf
   - Bytes: 200,808
   - sha256: dd10fd6f2e08ffce1675c77fe1cc9a178619ec865cdfa345505e8036f669913c
   - Coverage: 22 contracted wind TSO generators as of 28 Nov 2025, same
     fields

## Great Britain

No raw GB files are stored here. The GB leg is consumed from the UK-22
workspace (05-paper-workspaces/UK22-zombie-queue/data/processed/), whose own
MANIFEST.md documents the TEC register snapshots and REPD publications.

## Processed artefacts (G1/G2 outputs, derived from the raw files above)

Under data/processed/, all regenerated deterministically by code/ (SEED=0):
us_events.parquet (LBNL request-level event panel), ie_ecp22_status.csv and
ie_contracted.csv (parsed Irish statuses and contracted lists),
institutional_coding_table.csv and attrition_crosswalk.csv (the two released
atlas artefacts). Institutional citation dates were verified against the
primary regulators (FERC, Ofgem/NESO, CRU) on 2026-07-24; see
results/coding_crosswalk.json.
