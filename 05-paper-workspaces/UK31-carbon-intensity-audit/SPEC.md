# UK31 - The Wrong Shade of Green: Auditing the Carbon Intensity Signal That Steers Britain's Flexible Demand

Candidate code E7 (NEXT-WAVE-ENERGY.md) - Sector: energy, carbon signals and digital
infrastructure - Pillar coherence: the validation-and-measurement grammar (audit a public
operational signal against its own outturn; UK-8 backtest and UK-11 "what open data can and
cannot see" lineage).

Status: G1 (Stage-0 run; verdict MARGINAL) - Added 2026-07-21.
Tier 3 - Identification risk: moderate (crowding in the marginal-emissions corner plus
community-custodied archive), never causal.
Target ladder: Applied Energy then Energy Policy then Energy Economics.

## Working title

"The Wrong Shade of Green? Forecast Reliability and Decision Regret in the Carbon Signal
Steering Britain's Flexible Demand."

## The gap

The NESO / University of Oxford Carbon Intensity API is the operational green signal behind
smart-charging apps, "green" EV tariffs and consumer devices. Its forecasts are overwritten,
not archived: NESO publishes no historic forecast record and no accuracy statistics. A
community GitHub project (nmpowell/carbon-intensity-forecast-tracking) scrapes the API twice
hourly and commits what it sees, so the git history is the only surviving record of the
forecasts as they were published. The marginal-versus-average emissions critique is
academically active (an RSER 2025 evaluation rubric; a Nature Communications 2025 paper on
cascading marginal signals), but no academic audit of the specific operational GB signal
exists: neither its forecast accuracy at the horizons devices act on, nor the ex-post
decision regret of load-shifting on its advice (how often the signal moved load into
half-hours that turned out dirtier, on the API's own actuals), nor the wedge between its
average-intensity guidance and a marginal-emissions signal.

## Research questions

- RQ1: How accurate is the Carbon Intensity API forecast at the horizons that matter for
  automated devices (0 to 48 hours, national), and does accuracy degrade exactly when the
  signal is most valuable (high-variance, high-wind days, and near index-band boundaries)?
- RQ2: What is the realised decision regret of following the signal (simple threshold and
  optimal-window charging strategies) computed against ex-post actuals, in gCO2/kWh and in
  fraction-of-available-benefit-lost terms, and what is the detectable-regret floor of the
  design (MDE) so a small or null regret is itself a reportable result?
- RQ3: How large is the wedge between the API's average-intensity guidance and a
  marginal-emissions signal for the same half-hours, and for which decisions does the sign
  flip? (Scoped as bounds, not points; the marginal ground truth is unobservable.)

## Lead datasets (verified 2026-07-20/21; access status stated)

- Carbon Intensity API - actuals fully retrievable (open API, two-week windows, loopable;
  CC BY 4.0). Forecast history not officially archived (confirmed: NESO releases no historic
  forecasts and no accuracy figures). Live probe on 2026-07-21 returned both forecast and
  actual per half-hour.
- Community forecast archive - nmpowell/carbon-intensity-forecast-tracking (GitHub, MIT).
  Twice-hourly scrapes committed as per-month SQLite; national full-fidelity, regional and
  generation as change-logs; national + 18 regions; 0 to 48h horizons. Open, but
  community-custodied: provenance is documented and gaps are kept as gaps.
- Own forward capture - a twice-hourly mirror of the API, started now (the Companies House
  snapshot lesson: every un-captured slot is permanently unrecoverable). User-side standing
  action; see STAGE0.md.
- Elexon fuel-mix / interconnector data (open, programme infrastructure) for the
  marginal-wedge inference in RQ3. Not part of this download; a separate open input.

## Nearest neighbours and the delta

1. RSER (2025), "Towards objective evaluation of the accuracy of marginal emissions
   factors" - evaluation methodology for MEF models, not an audit of the GB operational
   signal.
2. Nature Communications (2025), "Cascading marginal emissions signals for green charging" -
   prospective signal design, not a reliability audit.
3. nmpowell forecast-tracking project (grey, GitHub) - the data custodian and a descriptive
   accuracy dashboard; not peer-reviewed, no decision-regret or marginal-wedge analysis.

Delta: the first academic reliability-and-consequences audit of the signal real devices
actually follow, with the decision-regret framing (forecast error translated into the metric
users care about) and the average-versus-marginal wedge quantified with explicit bounds. The
crowding risk from the active MEF literature is real and is why this is Tier 3; a fresh
literature re-scan is a G2 precondition.

## Method sketch (measurement-first)

Forecast-evaluation battery on the national record: per-horizon proper scores (MAE, RMSE,
bias) with bootstrap CIs, conditional on wind share, demand and proximity to index-band
boundaries; Diebold-Mariano / Giacomini-White comparison against naive persistence and
climatology benchmarks. Strategy simulation: charge-now versus follow-signal versus
perfect-foresight, scored on ex-post actuals, reported as regret in gCO2/kWh and as fraction
of achievable benefit lost. Marginal wedge (RQ3): computed from Elexon-based marginal-unit
inference with the RSER 2025 rubric's caveats adopted explicitly (report bounds, not points).
All measurement; the paper audits a public signal and does not claim behavioural effects.

## Guardrails (programme rules, all inherited)

- Public data only. Direct open downloads and the open API; no account, no wall bypass. The
  community archive is open-source (MIT) and its data derives from the CC BY 4.0 API;
  provenance and capture gaps are documented, never imputed as unchanged values.
- Measurement-first: no causal-identification headline. The design is a forecast evaluation
  plus a decision-consequence simulation plus a signalling wedge, in the UK-8 / UK-11 grammar.
- MDE for nulls: RQ2 carries mandatory detectable-regret arithmetic. If realised regret is
  small against forecast-error noise, the honest headline is the quantified regret floor plus
  the reliability evidence (the UK-11 template: what the open signal can and cannot deliver).
- Class-conditional metrics on the rare, decision-relevant events: accuracy and regret
  reported conditional on index band (very low to very high) and on wind-share regime, so the
  half-hours where the signal is most consequential are not averaged away.
- Every number from a deterministic, seeded Python pipeline (SEED=0); results files are the
  single source of truth; independent QA audit before any manuscript number (G2).
- Community-archive provenance is a first-class methods contribution: coverage, capture rate
  and gap handling are stated, and the 28-month coverage gap (see STAGE0.md) is a scoping
  boundary, not hidden.
- House style: 0 em dashes, British spelling, verified references (verified.csv), three-referee
  red team plus revisions (G5).

## Stage gates

- G0 scaffold: this SPEC and the workspace tree.
- G1 data-real: community archive downloaded; coverage, join and horizon observability
  verified on disk; own-forward-capture feasibility confirmed (code/00_stage0.py, STAGE0.md,
  results/stage0.json). Verdict this run: MARGINAL.
- G2 results-real: forecast-evaluation battery plus decision-regret simulation plus
  marginal-wedge bounds; QA audit; the abstract-carrying statistic (regret in gCO2/kWh)
  named and attacked first; MEF-literature re-scan repeated immediately before commitment.
- G3 draft: references verified, nearest-neighbour delta stated, provenance section written.
- G4 .docx via the shared converter (native OMML, house style).
- G5 red-teamed (three referees) plus revisions. Then commentary and programme report updated.

## Stage-0 outcome (this run)

MARGINAL. The core design (national forecast reliability and decision regret) is computable
and well-powered: 1,269,903 forecast-versus-actual error observations across 12 contiguous
months (2023-03 to 2024-02), horizons 0 to 48h fully populated, and 95.47% of target windows
carry both a 24 to 48h-ahead forecast and a settled actual. Thinness that scopes ambition:
the usable contiguous span is a single 12-month window (a 28-month gap to the resumed
2026-07 capture; no 2024 to 2026 coverage); the regional arm has no published actual, so
regional accuracy-versus-actual is not directly observable; and RQ3's marginal wedge needs
Elexon marginal-unit inference in a crowded literature. Full numbers in STAGE0.md.
