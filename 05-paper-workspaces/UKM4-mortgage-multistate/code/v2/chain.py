"""Wait for the sharded extraction, then build the panel and run the v2 grid pass."""
import subprocess, sys, time, os
from pathlib import Path
HERE = Path(__file__).resolve().parent
CODE = HERE.parent
PY = ("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
      "Summer 2026 Research/05-paper-workspaces/_shared-credit-data/.venv/bin/python")
PARTS = ("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-"
         "MacBook-Air-Portfolio-Summer-2026-Research/"
         "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm4_parts_v3")
def wait_shards():
    while True:
        n = len(list(Path(PARTS).glob("states_*.parquet")))
        drv = (HERE / "shard_driver.log").read_text()
        if "ALL SHARDS DONE" in drv:
            return n
        print(f"  waiting: {n}/107 parts", flush=True)
        time.sleep(60)
n = wait_shards()
print(f"extraction complete: {n} parts", flush=True)
for step in ["02_build_panel.py"]:
    r = subprocess.run([PY, str(CODE / step), "--parts-dir", PARTS],
                       stdout=open(HERE / (step + ".log"), "w"),
                       stderr=subprocess.STDOUT)
    print(f"{step} rc={r.returncode}", flush=True)
    if r.returncode:
        sys.exit(1)
r = subprocess.run([PY, str(HERE / "grid_pass.py")],
                   stdout=open(HERE / "grid_pass.log", "w"), stderr=subprocess.STDOUT)
print(f"grid_pass rc={r.returncode}", flush=True)
print("CHAIN DONE", flush=True)
