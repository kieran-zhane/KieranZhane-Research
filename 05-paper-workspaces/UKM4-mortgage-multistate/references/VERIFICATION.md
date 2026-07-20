# Reference Verification — UK-M4 Manuscript

Verified 2026-07-21 against primary sources (Crossref DOI records, arXiv, publisher/repository
pages, IDEAS/RePEc). Full detail in `references/verified.csv`. Summary: **9 of 12 references
CONFIRMED as cited; 3 are cited incorrectly** and need manuscript fixes (refs 5, 7, 8, plus a
stale status/spelling issue on ref 10 — see below). One reference (ref 1) has a genuine,
unresolved one-page pagination discrepancy across authoritative sources that is not clearly
attributable to either citation being wrong.

## Corrections required, most important first

### 1. Ref 5 — wrong authors entirely (not just a placeholder third author)

Manuscript currently reads:

> An, X., Cordell, L. and Roll, one (2021) Redefault risk in the aftermath of the mortgage
> crisis: why did modifications improve more than self-cures? Journal of Real Estate Research,
> 43(2).

The task brief assumed only the third author ("Roll, one") was a bad placeholder and that An
and Cordell were correct. **That is not what I found.** The paper with this exact title, in
this exact journal, volume, and issue is real and is indexed by Crossref at
DOI 10.1080/08965803.2021.1925518 — but its authors are:

**Paul S. Calem, Julapa Jagtiani, and Raman Quinn Maingi**

Pages are **145–180**. This is confirmed directly from the Crossref DOI metadata record (the
publisher-registered bibliographic data for that DOI), and is corroborated by the paper's
originating working-paper title match at the Federal Reserve Bank of Philadelphia (WP 18-02,
"Redefault Risk in the Aftermath of the Mortgage Crisis") and by independent search-result
snippets citing "Calem, Jagtiani, Maingi" for the same DOI/title (a SSRN listing and a
ResearchGate listing both under that author set; both pages 403'd on direct fetch so I could not
read them myself, but their titles/snippets in search results are consistent with the Crossref
record).

I could not find any real paper by An, Cordell, and a third author titled "Redefault risk in
the aftermath of the mortgage crisis..." Xudong An and Lawrence (Larry) Cordell are real,
frequent FRB Philadelphia co-authors on mortgage-crisis topics (e.g., "Mortgage Loss
Severities: What Keeps Them So High?", Real Estate Economics, 2021), which is almost certainly
the source of the mix-up — a different An/Cordell FRB Philadelphia working paper from the same
period got conflated with this one. There is no "Roll" among their known co-authors on this
topic.

**Action needed:** Replace the ref 5 author list with Calem, Jagtiani, and Maingi, and set pages
to 145–180. If the author intended to cite an actual An/Cordell paper instead (e.g. the loss-severity
paper), that is a different citation entirely and the in-text usage should be checked against
which claim it is supporting.

### 2. Ref 7 — title is wrong; authors/venue/volume/issue/pages are right

Manuscript currently reads:

> Djeundje, V.B., Crook, J. and Andreeva, G. (2025) Multi-state competing-risk transition
> probabilities and portfolio profitability. European Journal of Operational Research, 327(2),
> pp. 703 to 715.

Confirmed via IDEAS/RePEc (DOI 10.1016/j.ejor.2025.07.008) that the authors (Djeundje, Crook,
Andreeva), journal, volume 327, issue 2, and pages 703–715 are all correct — but the actual
title is:

**"The devil in the details: Dynamic prediction of loan portfolio profitability with
macroeconomic drivers through multi-state modelling"**

**Action needed:** Replace the title text only.

### 3. Ref 8 — author order is wrong (this one was not flagged in the manuscript at all)

Manuscript currently reads:

> Sirignano, J., Sadhwani, A. and Giesecke, K. (2021) Deep learning for mortgage risk. Journal
> of Financial Econometrics, 19(2), pp. 313 to 368.

Title, journal, volume, issue, pages, and year are all correct (confirmed via Crossref DOI
10.1093/jjfinec/nbaa025, and this matches the earlier SSRN working-paper title too). But the
published author order in the Journal of Financial Econometrics record is:

**Sadhwani, A., Giesecke, K. and Sirignano, J.** (alphabetical by surname), not Sirignano first.

**Action needed:** Reorder the authors to Sadhwani, Giesecke, Sirignano. This reference was not
flagged with "[verify ...]" in the manuscript, so it is worth double-checking in-text author-year
citations (e.g. "Sirignano et al. 2021" vs "Sadhwani et al. 2021") for consistency once fixed.

### 4. Ref 10 — spelling and stale "in press" status

Manuscript currently reads:

> Kundig, P. and Sigrist, F. (2026) A spatio-temporal machine learning model for mortgage
> credit risk: default probabilities and loan portfolios. European Journal of Operational
> Research, in press.

The paper is real (arXiv:2410.02846, matching title), but two things need fixing:

- Surname is **Kündig** (with umlaut), not "Kundig" — confirmed from the author's own ETH
  Zürich homepage and from the Crossref DOI record.
- It is **no longer in press**. It has a final Crossref record (DOI 10.1016/j.ejor.2025.10.039)
  with online publication 27 October 2025 and print publication **Volume 331, Issue 3, pages
  1022–1041, June 2026**.

**Action needed:** Fix the spelling to "Kündig" and replace "in press" with "331(3), pp.
1022–1041."

### 5. Ref 11 — title wording is off; still an unpublished preprint (no journal found)

Manuscript currently reads:

> Medina-Olivares, V., Xia, Y., Lessmann, S. and Klein, N. (2026) A semi-structured multi-state
> model for mortgage delinquency. Working paper.

Two issues:

- Author initial: the arXiv listing gives the second author as **Wangzhen Xia**, not "Xia, Y."
  as the manuscript has it (initial "Y." appears to be wrong — should be "W.").
- Exact title on arXiv (submitted 27 March 2026, arXiv:2603.26309) is **"Semi-structured
  multi-state delinquency model for mortgage default,"** not "A semi-structured multi-state
  model for mortgage delinquency."
- I found no evidence of journal acceptance anywhere (arXiv listing, web search, Crossref
  bibliographic search all came up empty for any non-arXiv venue). "Working paper" is a
  defensible generic label, but since it has a DOI-citable arXiv identifier, the manuscript
  should cite it as an arXiv preprint with the identifier rather than an undated "working
  paper," and re-check its status close to submission since it was posted very recently (four
  months before today).

**Action needed:** Fix the author initial (Xia, W.), correct the title wording, and cite as
"arXiv:2603.26309, preprint" rather than "Working paper."

### 6. Ref 1 — unresolved pagination discrepancy (informational only, no action forced)

Deng, Quigley and Van Order (2000), Econometrica 68(2) — the manuscript says pp. 275–308.
Crossref's DOI record and Google Scholar's auto-citation both say 275–307 (one page shorter);
IDEAS/RePEc, EconPapers, and the Econometric Society's own publications listing all say
275–308, matching the manuscript. I could not reach the Wiley publisher page or JSTOR directly
(both blocked the fetch) to break the tie authoritatively. Given two well-regarded sources
(RePEc/EconPapers/Econometric Society) already agree with the manuscript's existing "275 to
308," I am not recommending a change, but flagging that Crossref/Google Scholar disagree by one
page in case a copy-editor wants to check the physical journal issue directly.

### 7. Ref 12 — cosmetic only

Austin, Putter, Giardiello, and van Klaveren (2022) — the manuscript's title drops the
parenthetical abbreviation "(ICI)" that appears in the published title ("Graphical calibration
curves and the integrated calibration index (ICI) for competing risk models"). Not a
substantive error; optional fix.

## Full verdict tally

- CONFIRMED as cited (no changes needed): refs 1 (with the pagination caveat above), 2, 3, 4,
  6, 9, 12 — **7 references**.
- UNVERIFIED as currently cited, but the real underlying work was located and confirmed under
  corrected details: refs 5, 7, 8, 10, 11 — **5 references**.
- Nothing was left completely unresolved / unconfirmable in existence — every one of the 12
  references corresponds to a real, locatable work. The issues are citation-detail errors
  (authors, title, pagination, status), not fabricated sources.
