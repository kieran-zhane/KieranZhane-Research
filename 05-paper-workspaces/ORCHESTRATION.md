# Research Orchestration Structure

**Supervisor:** the main session (Fable 5) — dispatches, reviews every agent's output against the [protocol](PAPER-PROTOCOL.md), gates promotion G0→G4, resolves conflicts, owns the final manuscripts.

## Agent roles

| Role | Model | Responsibility |
|---|---|---|
| **Pipeline agents** (per paper) | Fable 5 | Download real data, build numbered runnable pipelines, compute results, generate figures, write RESULTS.md/BLOCKERS.md. One per paper; never fabricate. |
| **Shared-infrastructure agents** | Fable 5 | Cross-paper data assets: Companies House bulk parser + Gazette insolvency event stream (feeds UK-1, UK-6, UK-9, UK-10). |
| **QA auditors** (per completed pipeline) | Fable 5 | Independently re-run the pipeline from the manifest, check every RESULTS.md number reproduces, verify figure–code correspondence, licence compliance. Written audit verdict required before G2 is confirmed. |
| **Reference verifiers** (per manuscript) | Fable 5 | Verify every citation resolves (DOI-first), supports its exact claim, and upgrade citations to highest-impact peer-reviewed sources. Populate `references/verified.csv`. Mandatory before G3. |
| **Documentation/repo agents** | Sonnet 5 | READMEs, status boards, file organisation, git commits/pushes (scoped `git add` only — never `add -A` while pipelines run). |
| **Manuscript agents** (per paper at G2+) | Fable 5 | Draft full manuscript around computed results only; pending sections explicitly marked. Supervisor reviews before reference-verification pass. |
| **Red-team reviewers** (per completed paper, ×3) | Fable 5 | Independent referee reports written explicitly from the primary target journal's reviewer viewpoint (three distinct personas; no cross-visibility). All suggestions implemented; supervisor adjudicates contradictions; response-to-reviewers memo records every point. |

## Dispatch state

| Paper | Pipeline | QA | References | Manuscript |
|---|---|---|---|---|
| UK-2 supplier failure | ✅ Rev 2 complete | ✅ G2 confirmed (audit: CONFIRM WITH CORRECTIONS, Rev 2 applied) | — | 🟡 running |
| UK-4 green redlining | ✅ Rev 2 complete | ✅ G2 confirmed (audit: CONFIRM G2 WITH CORRECTIONS, Rev 2 applied) | 🟡 running | ✅ done |
| UK-7 renewables CfD | ✅ pipeline complete | ✅ G2 confirmed (audit: CONFIRM WITH CORRECTIONS, applied) | 🟡 running | ✅ done |
| UK-8 scenario backtest | ✅ Rev 2 complete | ✅ G2 confirmed (audit: CONFIRM WITH CORRECTIONS, Rev 2 applied) | 🟡 running | ✅ done |
| UK-11 retrofit resilience | ✅ Rev 2 complete | ✅ G2 confirmed (audit: CONFIRM G2 WITH CORRECTIONS, Rev 2 applied) | 🟡 running | ✅ done |
| UK-12 EPC performance gap | ✅ Rev 2 complete | ✅ G2 confirmed (audit: CONFIRM G2 WITH CORRECTIONS, Rev 2 applied) | — | 🟡 running |
| CH+Gazette shared infra (→ UK-6/9/10) | ✅ complete — UK-10 pipeline running, UK-6/9 queued | — | — | — |
| UK-1, UK-5 | ⏸ blocked: EPC bulk registration (user) | | | |
| UK-3 | ⏸ blocked: UKDS registration (user) | | | |
| UK-10 | 🟡 running (shared infra complete) | | | |

*(Board maintained by the Sonnet documentation agent as states change.)*

## Flow per paper

Pipeline (Fable) → **Supervisor review** → QA audit (Fable) → G2 confirmed → Manuscript draft (Fable) → **Supervisor review** → Reference verification (Fable) → G3 → journal-format .docx + visual abstract → G4 → **Red team ×3 (Fable, independent target-journal referee personas)** → all changes implemented, contradictions adjudicated, response memo written → reference re-verification if citations changed → **Supervisor final check** → G5 submission-ready → Sonnet agent commits/pushes.
