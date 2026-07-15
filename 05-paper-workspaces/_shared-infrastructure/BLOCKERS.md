# BLOCKERS and scoped-down items — _shared-infrastructure

Per protocol: nothing here was worked around silently; each item says exactly
what was done instead and what unblocking requires.

## 1. Gazette fair-use crawling window (scoped, not blocked)
The Gazette fair-use policy (retrieved 2026-07-15) requires automated
crawling between **21:00–07:00 UK** at ≤5 requests/10 s. This build started
at ~19:35 BST, so daytime Gazette traffic was limited to a 6-request smoke
test plus a handful of single-page capability probes; the bulk sample pull
(~550 pages) was queued to start after 21:00 BST at 2.5 s/request (80% of
the permitted rate) with an identifiable User-Agent including a contact
address. The queued job was killed by a session usage limit before 21:00;
on session resumption the pull was executed 22:23–~22:50 BST on 2026-07-15 —
inside the sanctioned 21:00–07:00 window. Timing facts recorded in
docs/gazette_pull_run.log.

## 2. CVL resolution notices: company number not in feed snippet (scoped)
The feed's truncated content snippet for "Resolution for winding-up" notices
usually ends before the company number appears (measured extraction: ~9% on
the smoke sample). Scoped-down solution shipped today: also pull the paired
"Appointment of Liquidators" notices (company number leads the snippet) for
the same window. Full fixes (per-notice fetches overnight, or name+postcode
matching) are costed in docs/SCALE-PLAN.md §3 — not run today because
per-notice fetches for ~21k notices ≈ 12 h of overnight window.

## 3. Full accounts corpus needs more disk than this machine has free
Full iXBRL corpus is ~110 GiB zipped; this machine has 66 GiB free. Today's
build parsed ONE monthly file (May 2026, 1.84 GiB, 258,176 filings) end to
end as the parser test bed. Scale options (delete-after-parse loop, or one
cloud VM day) are costed in docs/SCALE-PLAN.md §1. No user action needed
unless the cloud route is preferred, in which case: provisioning a VM.

## 4. Gazette notice-taxonomy endpoint is auth-only (worked around openly)
`/notice-taxonomy/data.json` returns HTTP 500 anonymously (DevDocs say
authenticated-only). The category G-codes used here were instead read from
the public insolvency search page's facet checkboxes (documented with the
full code→label map in docs/INFRASTRUCTURE.md). Registration (free) would
give the canonical taxonomy — optional user action if we want the full tree.

## 5. Historic Basic Company Data snapshots do not exist officially
Companies House hosts only the current month's Basic snapshot. Register
status *as of* past dates cannot be downloaded retroactively. Mitigation in
docs/SCALE-PLAN.md §2 (start monthly captures now; reconstruct history from
event streams). This is a data-availability fact, not a fixable blocker.

## 6. Nested XBRL zip packages inside the accounts product (documented gap)
214 of 258,390 members of the May 2026 accounts file (0.08%) are nested
`.zip` pure-XBRL packages (typically large companies). The parser counts and
skips them; extraction coverage rates are computed over the 258,176 iXBRL
html filings. Adding a nested-zip XBRL path is straightforward if the three
papers need those (mostly large, non-SME) entities.
