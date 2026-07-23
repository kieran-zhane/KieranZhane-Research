# UK-42 raw data manifest

All files retrieved 2026-07-23. All sources are in English; no translation
mapping is required. sha256 values computed by code/00_stage0.py on the files
as stored. Total stored: about 17.8 MB, far under the 2 GB cap.

## United States

1. LBNL_Ix_Queue_Data_File_thru2025.xlsx
   - Source: https://emp.lbl.gov/sites/default/files/2026-05/LBNL_Ix_Queue_Data_File_thru2025.xlsx
     (linked from https://emp.lbl.gov/queues, Queued Up 2026 edition; data file
     updated May 2026)
   - Bytes: 15,571,236
   - sha256: 794582d3281c6a30a172d94a94dab29d84d02531a1e19e10b807bbe66db2c2c0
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
   - sha256: 36406ffe7bda5076c34ba46f2ba46b3bf3735a53dbb0575587abd05340552d51
   - Coverage: initial Category A list, ECP-2.2 2021 batch (85 projects,
     stated total 2,897 MW), per-project facility, applicant, county,
     coordinates, generator type, MEC
3. 2021-Batch-ECP-2.2-Results-TSO-Publication_May-2022_Final.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/2021-Batch-(ECP-2.2)-Results-TSO-Publication_May-2022_Final.pdf
   - Bytes: 245,614
   - sha256: 169a964c85e43608caff8f0273aa1a2ad04b7fc0c1c46e26ff0aa791f4d5e173
   - Coverage: ECP-2.2 TSO Category A leg baseline (28 projects with offer
     quarter, coordinates, MEC, assumed node, planning reference)
4. 2021-Batch-ECP-2.2-Results-TSO-Publication-October-2024.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/2021-Batch-ECP-2.2-Results-TSO-Publication-October-2024.pdf
   - Bytes: 309,039
   - sha256: 13038cbf933bc30ec9911db06012b710828621568371bb1bfcffff96361ec49e
   - Coverage: same 28-project TSO leg restated with an explicit per-project
     Status column (Contracted, Energised, Live, Removed, Lapsed)
5. 2022-Batch-ECP-2.3-Results-Joint-SO-Publication_June-2023_Final.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/2022-Batch-(ECP-2.3)-Results-Joint-SO-Publication_June-2023_Final.pdf
   - Bytes: 328,017
   - sha256: 72125952e6bb2092683a44d1a959d9e70489cc2f6ec755c67359012892a949b6
   - Coverage: ECP-2.3 2022 batch results (Category A summary 61 projects,
     2,499.8 MW, plus further category lists)
6. 2024-Batch-ECP-2.5-Results-JSO-Publication-January-2025.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/2024-Batch-ECP-2.5-Results-JSO-Publication-January-2025.pdf
   - Bytes: 272,384
   - sha256: f88fe4d72aa097c7edc0455efbe282a97d9527377340dbe72b0dcb742d19551f
   - Coverage: ECP-2.5 2024 initial batch (65 projects, 4,509 MW, eastings and
     northings format with planning references)
7. 2024-Batch-ECP-2.5-ECP-2.5.1-Results-JSO-Publication-May-2025.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/2024-Batch-ECP-2.5-ECP-2.5.1-Results-JSO-Publication-May-2025.pdf
   - Bytes: 379,298
   - sha256: f0bc6ba3e6416b50cbca80c37b6e8571893e51ee3021ffb61010c9d6d8fdea55
   - Coverage: ECP-2.5 and 2.5.1 final batch restatement, May 2025 (held for
     G1; not parsed at Stage-0)
8. TSO-Contracted-Non-Wind-Report-28-11-2025.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/TSO-Contracted-Non-Wind-Report-28-11-2025.pdf
   - Bytes: 320,055
   - sha256: 70ba22607c03d887a2949e35a465d67994dbb87292e0247447c2892440bfc86e
   - Coverage: 106 contracted non-wind TSO generators as of 28 Nov 2025, with
     TSO ref, node, processing batch (ECP-1 through ECP-2.5 and others), type,
     MEC and signed date
9. TSO-Contracted-Wind-Report-28-11-2025.pdf
   - Source: https://cms.eirgrid.ie/sites/default/files/publications/TSO-Contracted-Wind-Report-28-11-2025.pdf
   - Bytes: 200,808
   - sha256: dd10fd6f2e08ffce17b18edd9b18014f0ae94e26a20b1ac8551716e91838ca35
   - Coverage: 22 contracted wind TSO generators as of 28 Nov 2025, same
     fields

## Great Britain

No raw GB files are stored here. The GB leg is consumed from the UK-22
workspace (05-paper-workspaces/UK22-zombie-queue/data/processed/), whose own
MANIFEST.md documents the TEC register snapshots and REPD publications.
