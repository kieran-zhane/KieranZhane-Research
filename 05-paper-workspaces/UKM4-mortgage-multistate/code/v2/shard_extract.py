import subprocess, sys, os
from pathlib import Path
HERE = Path(__file__).resolve().parent
CODE = HERE.parent
PY = "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/_shared-credit-data/.venv/bin/python"
sys.path.insert(0, str(CODE.parents[1] / "_shared-credit-data" / "code"))
from gse_freddie import discover_files
ROOT = CODE.parents[2] / "02-datasets" / "Freddie Data"
PARTS = ("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-"
         "MacBook-Air-Portfolio-Summer-2026-Research/"
         "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm4_parts_v3")
keys = sorted(p.key for p in discover_files(ROOT))
N = 5
procs = []
for s in range(N):
    sub = keys[s::N]
    log = open(HERE / f"extract_shard{s}.log", "w")
    procs.append(subprocess.Popen(
        [PY, str(CODE / "01_extract_states.py"), "--parts-dir", PARTS,
         "--quarters", *sub], stdout=log, stderr=subprocess.STDOUT))
    print(f"shard {s} pid {procs[-1].pid} n={len(sub)}", flush=True)
for p in procs:
    p.wait()
print("ALL SHARDS DONE", flush=True)
