Kieran Zhane
Independent Author
kieranzhane@gmail.com

The Editor
Statistical Journal of the IAOS

Dear Editor,

I am submitting "A Contrast a Reader Can Form but Cannot Read: Dispersion Rather Than
Thin Counts in an Official Arrears and Possessions Table, and a Documentation-First
Restriction Procedure" for consideration as a research article.

The paper takes a comparison that any reader of a published UK regulatory return can
form, and shows why it cannot be read. Sheet 1.7 of the FCA and Bank of England Mortgage
Lenders and Administrators Return reports arrears cases and possessions separately for
regulated and non-regulated lending. Setting one book's change in possessions per arrears
case against the other's over 2009 to 2025 gives a compression contrast of 5.6965. The
arithmetic is sound and the eight cells that adjudicate it each carry thousands of
possessions, so the usual reasons for distrusting a ratio do not apply.

The paper's contribution is the diagnosis of why it is unreadable anyway, and it is not
the reason a careful reader would look for. The binding constraint is dispersion rather
than sample size: quasi-Poisson overdispersion of 280.05 against the 18.13 those cell
counts can carry. At Poisson dispersion the same counts would give a standard error of
0.0470, comfortably decisive; the observed figure is 0.786018 against a 0.20 threshold.
That is not a small-numbers problem and it is not a pandemic artefact, standing at 152.79
in a window containing no pandemic quarter, a figure the paper reports as weakened
because it is sensitive to the trend specification.

Two documented reporting changes sit inside the comparison. The workbook's own notes date
a second-charge reclassification to 2016Q1, inside the comparison window. A further note reclassifies arrears
cases as possessions inside the terminal endpoint year.

The second contribution is a documentation-first restriction procedure that decides
whether a published administrative comparison can bear an interpretive reading at all. It
fixes label-stable segments from the publisher's documentation rather than from the data,
excises the contaminated span, and carries a power floor so that thin evidence returns
UNDERPOWERED rather than a favourable reading. It is one module with no series-specific
branch, it returns COLLAPSES on a panel where the contrast is false by construction and
SURVIVES at 21 of 21 seeds on one where it is true, and its screening primitive can be
formed from published counts alone.

I want to be explicit about what the paper does not claim. It reaches no conclusion about
whether conduct regulation compressed the possession funnel, in either direction, and
says so in the introduction rather than at the end. An earlier version of this work
attempted that interpretive claim across four jurisdictions; the claim did not survive
its own verification and has been withdrawn in full rather than weakened. The paper also
does not establish how often this table's condition arises elsewhere: on the panel
assembled here it is the minority condition, and the manuscript says so.

The work uses only public data. The MLAR workbook is published by the FCA and the Bank of
England and requires no registration. All results are produced in Python and the analysis
code accompanies the paper.

The manuscript is original, is not under consideration elsewhere, and has not been
published previously. I have no competing interests to declare and no funding to report.

Yours sincerely,

Kieran Zhane
