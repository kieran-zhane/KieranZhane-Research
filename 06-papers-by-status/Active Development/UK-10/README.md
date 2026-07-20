# UK-10: BritCredit

Full title: BritCredit: An Open Benchmark for SME Default Prediction from National Registers
Target journal: European Journal of Operational Research (ladder: then International Journal of Forecasting, then Decision Support Systems)
Status: pipeline in progress

UK-10 aims to build the first open, large-scale SME default benchmark: credit machine-learning papers currently recycle stale Kaggle datasets, and the reproducibility critique of that practice is now a standard referee objection. The UK is the only G7 economy whose full company-accounts filing set (iXBRL, roughly two million SME filers) and event-dated insolvency record (the Gazette) are both fully open, which makes a national-universe benchmark possible here in a way it is not elsewhere.

The pipeline is under active construction, with four stages committed and running: accounts expansion (code/01_expand_accounts.py), Gazette CVL (creditors' voluntary liquidation) extension (code/02_gazette_extend_cvl.py), benchmark construction (code/03_build_benchmark.py), and baseline models (code/05_baselines.py), with run logs for accounts expansion and Gazette extension already recorded in docs/. The paper was queued behind the shared Companies House and Gazette insolvency-event infrastructure that also feeds UK-6 and UK-9, and has now moved into its own build.

This is the natural UK companion dataset to the methods trio (UK-M1 to UK-M3), which is built on US Freddie Mac data; UK-10 becomes their UK-first counterpart once built, rather than a prerequisite for them, since all three methods papers are already submission-ready.

This folder carries no heavy copies, since the paper has not reached a manuscript. The workspace at [`05-paper-workspaces/UK10-britcredit-benchmark/`](../../../05-paper-workspaces/UK10-britcredit-benchmark/) is the source of truth for the pipeline and its logs.
