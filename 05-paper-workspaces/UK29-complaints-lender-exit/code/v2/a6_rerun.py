"""A6 CONTROL-T support: a full clean pipeline re-run into a scratch tree.

Nothing in the workspace is written: uk29lib.PROCESSED and uk29lib.RESULTS are
repointed at a scratch directory before the pipeline scripts are executed, so
the stored panels and results objects are untouched and the regenerated ones
can be compared against them.

Usage: a6_rerun.py <scratch_dir>
"""

import os
import runpy
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
sys.path.insert(0, CODE)
sys.path.insert(0, HERE)

import uk29lib as L  # noqa: E402

SCRATCH = sys.argv[1]
os.makedirs(SCRATCH, exist_ok=True)
PROC = os.path.join(SCRATCH, "processed")
RES = os.path.join(SCRATCH, "results")
os.makedirs(PROC, exist_ok=True)
os.makedirs(RES, exist_ok=True)

# Stage-0 output that 01_panel.py does not regenerate but later scripts read.
for f in ("stage0.json",):
    src = os.path.join(L.RESULTS, f)
    if os.path.exists(src):
        shutil.copy(src, os.path.join(RES, f))

L.PROCESSED = PROC
L.RESULTS = RES

os.chdir(CODE)
for script in ("01_panel.py", "02_headline.py", "03_attack.py",
               "04_support.py", "9x_redteam_fixes.py"):
    t0 = time.time()
    print(f"### {script}", flush=True)
    runpy.run_path(os.path.join(CODE, script), run_name="__main__")
    print(f"### {script} done in {time.time() - t0:.1f}s", flush=True)
print("CLEAN RE-RUN COMPLETE ->", RES, flush=True)
