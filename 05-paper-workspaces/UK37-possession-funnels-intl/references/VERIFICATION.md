# UK-37 reference verification

> **Note on numbering**: the `## Pass 1` section below was written against an
> earlier, 19-row state of `verified.csv`, before the manuscript revision
> added 12 new literature references and the reference list was renumbered.
> Its ref-`[n]` labels (e.g. "ref [19]" = the FCA/Mortgage Charter orphan) do
> **not** correspond to the current row numbers in `verified.csv` (current
> row 19 is now the Central Bank of Ireland open-data reference). Pass 1's
> findings about specific documents (CCMA, Start Mortgages v Gunn, Gerardi et
> al., the Spanish statutory instruments, the US foreclosure-literature trio,
> the data-source refs) still stand and were not re-checked here. `## Pass 2`
> covers the 12 new rows added at revision and gives the current combined
> tally for the full, now-30-row CSV.

## Pass 2 (this pass): the 12 new literature references

12 new rows (current CSV rows 4, 5, 6, 7, 9, 10, 11, 12, 16, 17, 18, 30) were
added at revision, all initially marked UNVERIFIED. Each was checked against
public sources (web search, CrossRef, PDF text-stream extraction, publisher
and RePEc/IDEAS pages) and against the specific manuscript sentence carrying
its `[n]` marker (MANUSCRIPT.md lines 36, 48, 184, 245).

### Tally (12 new refs)

- CONFIRMED: 9 (rows 4, 5, 6, 7, 9, 11, 16, 17, 18)
- CORRECTED: 2 (rows 12, 30)
- PROBLEM: 1   (row 10)

### The one PROBLEM: row 10, McCann (2014), "Modelling the Distribution of Mortgage Debt"

This citation does not check out and looks fabricated. Three independent
checks contradict it:

1. Central Bank of Ireland Research Technical Paper **05/RT/14** — the
   series number given in the CSV — is in fact McCarthy, Y. and McQuinn, K.,
   "Deleveraging in a highly indebted property market: Who does it and are
   there implications for household consumption?", a different paper by
   different authors.
2. The exact title "Modelling the Distribution of Mortgage Debt" belongs to
   a real but completely unrelated paper: Levina, Sturrock, Varadi and
   Wallis, Bank of England Staff Working Paper No. 808 (2019) — not McCann,
   not Central Bank of Ireland, not 2014.
3. A full 2013-2015 publication list for Fergal McCann (IDEAS/RePEc author
   ID pmc136) contains no paper with this or a similar title. His actual
   contemporaneous mortgage-arrears work is titled things like "Some
   defaults are deeper than others: Understanding long-term mortgage
   arrears" (05/RT/15, 2015).

This reads as a hallucinated reference assembled from a real institution, a
real author and a real (but mismatched) paper title. It affects
MANUSCRIPT.md line 36: "McCann models the distribution of mortgage debt and
the resolution of distress [10]." Recommend the author either drop the
citation or substitute McCann's actual long-term-arrears paper (05/RT/15,
2015).

### Corrections (real papers, wrong bibliographic fields)

- **Row 12** (Danne and McGuinness): cited as "Mortgage restructuring and
  the resolution of mortgage arrears" with no series number. The actual
  paper (confirmed by decompressing the PDF's own text streams, dated 30
  June 2016) is "Mortgage modifications and loan performance," Research
  Technical Paper **05/RT/16**. Authors and year are correct; content
  supports the manuscript's claim about restructured-loan performance after
  permanent modification.
- **Row 30** (Gutierrez and Delclos): cited as "The uneven geography of
  evictions in Spain's Great Recession," International Journal of Urban and
  Regional Research, 40(6), 1093-1109 — no such article exists in that
  journal/volume/issue. The real paper by the same authors and year is "The
  uneven distribution of evictions as new evidence of urban inequality: A
  spatial analysis approach in two Catalan cities," Cities, 56, 101-108,
  DOI 10.1016/j.cities.2016.04.007. It supports the manuscript's general
  "desahucios literature" point about distributional incidence, though it
  does not itself cover the COVID-era/cost-of-living extensions named in the
  same sentence (it is cited only for the general point, alongside two
  Spanish statutory refs and the Aziz ruling for the specific policy history).

### Confirmed exactly or near-exactly as cited (9 of 12)

- **Row 4** ESRB (2019), *Macroprudential approaches to non-performing
  loans* — real report, 28 Jan 2019.
- **Row 5** Aiyar et al. (2015), IMF SDN/15/19, *A Strategy for Resolving
  Europe's Problem Loans* — authors/title/number match exactly.
- **Row 6** ECB (2017), *Guidance to banks on non-performing loans* —
  published 20 March 2017, matches exactly.
- **Row 7** Caballero, Hoshi and Kashyap (2008), AER 98(5), 1943-1977, DOI
  10.1257/aer.98.5.1943 — exact match.
- **Row 9** Kelly and O'Malley (2016), *Journal of Financial Stability*
  22, 1-9, DOI 10.1016/j.jfs.2015.09.005 — exact match (also circulated as
  CBI RT 13/RT/11).
- **Row 11** Lydon and McCann (2017) — exact match; added the precise
  series identifier, Vol. 2017 No. 5 (05/EL/17).
- **Row 16** Djankov, McLiesh and Shleifer (2007), JFE 84(2), 299-329, DOI
  10.1016/j.jfineco.2006.03.004 — exact match.
- **Row 17** Djankov, Hart, McLiesh and Shleifer (2008), JPE 116(6),
  1105-1149, DOI 10.1086/595015 — exact match per RePEc/EconPapers indexing
  (a few secondary mirrors round the end page to 1150; same article, no
  correction made).
- **Row 18** World Bank (2020), *Doing Business 2020* — real flagship
  report, Enforcing Contracts/Resolving Insolvency indicators match the
  manuscript's description exactly.

All nine were also checked against their specific manuscript sentences
(lines 36 and 48): the Irish arrears-corpus refs (9, 11) support the
reservoir/forbearance framing; the NPL/zombie-lending refs (4, 5, 6, 7)
support the financial-stability commensurability thesis; the
creditor-rights/enforcement refs (16, 17, 18) support the cross-country
enforcement framing. All matched.

## Combined tally, full CSV (30 rows, both passes)

- CONFIRMED: 17
- CORRECTED: 12
- PROBLEM: 1 (row 10, McCann 2014 — see above; Pass 1's orphan-reference
  PROBLEM was against the pre-renumbering CSV and no longer applies to a
  specific current row without re-checking, since renumbering shifted every
  reference below the insertion point)

Full detail, per reference, is in `references/verified.csv`.

## Pass 1 (earlier pass, pre-renumbering, 19-row CSV)

19 references checked against public sources (web search, CrossRef, doi.org
resolution, BAILII, EUR-Lex, BOE, INE, CGPJ, courts.ie, and the project's own
data manifest), and each citation was checked against the specific manuscript
sentence it is attached to, not just against its own existence.

### Tally

- CONFIRMED: 8  (refs 4, 5, 7, 8, 9, 10, 12, 13)
- CORRECTED: 10 (refs 1, 2, 3, 6, 11, 14, 15, 16, 17, 18)
- PROBLEM: 1    (ref 19)

Full detail, per reference, is in `references/verified.csv`; this file
summarises what needs the writer's attention.

### The one real PROBLEM: ref [19]

**Ref [19]** (Financial Conduct Authority, 2023, MCOB and the Mortgage
Charter) is never cited anywhere in the manuscript body, tables, or appendix.
A full grep of every `[n]` marker in `manuscript/MANUSCRIPT.md` up to the
References section turns up citations 1 through 18 exactly once or twice
each, and 19 zero times; `[19]` appears only inside the reference-list entry
itself (line 309). It is therefore an orphan reference: it cannot be
supporting any claim because it is not attached to one. This is the one item
that needs writer action: either restore a citation marker at the sentence
that should carry it (most likely candidate: the discussion of MCOB
forbearance rules or the Mortgage Charter that the companion UK-16 paper
covers, since UK-37 discusses conduct regulation generally in Section 1 and
7.1 without a marker) or delete the reference.

Separately, even if reattached, the venue attribution is imprecise: the
"Mortgage Charter" is not part of the FCA Handbook/MCOB sourcebook. It is a
separate voluntary agreement between HM Treasury, the FCA and mortgage
lenders, published June 2023 on GOV.UK, alongside (not inside) the MCOB
Handbook. Both documents are real; only their joint venue label is wrong.

### Corrections made (bibliographic fields, not claim-support failures)

- **Ref [1]** (companion UK-16 working paper): the cited title, "Arrears
  Without Possessions: Conduct Regulation and the Compression of Mortgage
  Enforcement in the United Kingdom, 1999 to 2026," does not match the
  companion paper's actual current title anywhere in the UK-16 workspace or
  its git history. The real title is "Arrears Without Possessions: The UK
  Mortgage Forbearance Wedge Is Confined to the Regulatory Perimeter." The
  substance of what UK-37 attributes to it (regulated-book compression
  factor 2.55 to 3.82, non-regulated-book parity at 0.98) matches the UK-16
  abstract exactly, so the citation supports its claim; only the title string
  is wrong and needs fixing in the manuscript's reference list and any
  in-text mention. No DOI exists, correctly, since it is an unpublished
  internal working paper.

- **Ref [2]** (CCMA): the cited centralbank.ie URL 404s. Replaced with the
  live direct PDF of the 2013 Code (effective 1 July 2013). Document and
  claim support both fine.

- **Ref [3]** (Start Mortgages v Gunn): the cited URL was the courts.ie
  homepage, not the judgment. Case is real and correctly described;
  replaced with the actual judgment text on BAILII
  (bailii.org/ie/cases/IEHC/2011/H275.html).

- **Ref [6]** (Gerardi, Lambie-Hanson and Willen, 2013, JUE): **the cited DOI
  is wrong and points to a different paper.** 10.1016/j.jue.2012.07.003
  resolves via CrossRef/doi.org to Lee, Ries and Somerville, "Repairs under
  imperfect information," Journal of Urban Economics 73(1), pp. 43-56 — a
  different article in the same volume/issue. The correct DOI, confirmed
  independently via CrossRef and RePEc/IDEAS, is 10.1016/j.jue.2012.06.003.
  Authors, year, title, journal, volume/issue/pages (73(1), 1-17) are all
  correct as cited; only the DOI's last two digits were transposed. This is
  exactly the kind of error the writer flagged for extra scrutiny, and it was
  real. The citation does support its claim (judicial protections delay but
  do not prevent foreclosure) once the DOI is fixed.

- **Refs [14], [15], [16], [17], [18]**: source URLs were generic homepages
  (ine.es, poderjudicial.es, boe.es, or a CURIA search-results page) rather
  than the specific document/dataset. Replaced with precise, verified deep
  links matching the actual sources used in the project's own data manifest
  (`data/raw/MANIFEST.md`) or the specific statute/case page: INE jaxiT3
  table t=7709; CGPJ "Efecto de la crisis" series page; BOE act pages for
  RDL 6/2012 (BOE-A-2012-3394), RDL 27/2012 (BOE-A-2012-14115) and Ley 1/2013
  (BOE-A-2013-5073); EUR-Lex document page for CJEU C-415/11 (Aziz).

- **Ref [11]** (MoJ possession statistics): CSV formatting fix only (the
  verdict cell contained unescaped commas); no bibliographic change. Source
  confirmed live and correct.

### Confirmed exactly as cited

Refs [4] O'Malley (2021, JoF 76(2), 623-650, DOI 10.1111/jofi.12990), [5]
Mian, Sufi and Trebbi (2015, JoF 70(6), 2587-2634, DOI 10.1111/jofi.12310),
and [7] Ghent and Kudlyak (2011, RFS 24(9), 3139-3186, DOI 10.1093/rfs/hhr055)
were all confirmed bibliographically exact via CrossRef, with no changes
needed. Each was also checked for claim support:

- [4] O'Malley: manuscript says it "uses the enforcement lapse created by the
  Dunne judgment as a source of variation in repossession risk" on
  "restricted loan-level Central Bank of Ireland data" with a causal design.
  Matches the paper's actual design (quasi-experimental variation from the
  Irish court ruling, difference-in-differences, removal of repossession
  risk raises default).
- [5] Mian, Sufi and Trebbi: manuscript says it "use[s] the judicial
  requirement as an instrument for the speed and volume of foreclosure and
  trace[s] its effect on house prices and the real economy." Matches
  exactly.
- [6] Gerardi, Lambie-Hanson and Willen: manuscript says it "show[s] that
  borrower-protection requirements, including the judicial route, lengthen
  the foreclosure timeline without materially changing the eventual outcome
  for most borrowers." Matches the paper's actual finding (delay without
  prevention; delinquent-borrower build-up).
- [7] Ghent and Kudlyak: manuscript says "we take it from Ghent and Kudlyak
  [7], whose table 1 classifies the states by foreclosure procedure and
  recourse." Confirmed the paper's Table 1 does classify US states on both
  dimensions.

Data-source refs [8]-[13] (Central Bank of Ireland arrears/repossessions
open data, Courts Service of Ireland, FCA/BoE MLAR, Ministry of Justice,
Freddie Mac SFLLD, FHFA FPR report) were all confirmed live and, where a
project data manifest exists (`data/raw/MANIFEST.md`), cross-checked against
the exact dataset IDs, file names and vintages the pipeline actually
downloaded — all matched.

### Not checked further

Regulatory/statutory texts (refs 2, 3, 16, 17, 18) and datasets (refs 8-15)
are, per instructions, verified as real and correctly described rather than
run through a peer-review lens; a website/portal source is the right kind of
citation for them. None showed signs of fabrication.
