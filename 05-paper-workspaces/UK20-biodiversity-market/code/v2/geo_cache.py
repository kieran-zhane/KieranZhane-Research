"""UK-20 v2: workspace-local cache for the shared geography build.

The v2 scripts all need the same `lib_geo.Geo` object, which costs a few
minutes to build (point-in-polygon over every LSOA population-weighted
centroid against the NCA polygons).  Earlier revisions cached it in a
per-session temporary directory, which made the envelope unreproducible for
anyone else.  The cache now lives inside the workspace at
`code/v2/_cache/` and is REGENERATED FROM THE PIPELINE when absent: every
input it needs (`data/raw/nca_england_27700.json`,
`data/raw/lad24_bgc_27700.json`, `data/raw/lsoa11_pwc_27700.json`,
`data/processed/allocations.parquet`, `data/processed/lsoa_imd.parquet`) is
in the repository, so a cold start reproduces it exactly.

The cache is a pure function of those five files: `stamp()` records their
sizes and mtimes-free content lengths so a stale pickle is rebuilt rather
than silently reused.
"""
import hashlib
import json
import pickle
import sys
import time
from pathlib import Path

V2 = Path(__file__).resolve().parent
sys.path.insert(0, str(V2))

import lib_geo as G  # noqa: E402

CACHE_DIR = V2 / "_cache"
GEO_CACHE = CACHE_DIR / "uk20_geo.pkl"
INT_CACHE = CACHE_DIR / "uk20_intersect.pkl"
STAMP = CACHE_DIR / "uk20_geo.stamp.json"

INPUTS = [G.RAW / "nca_england_27700.json",
          G.RAW / "lad24_bgc_27700.json",
          G.RAW / "lsoa11_pwc_27700.json",
          G.PROC / "allocations.parquet",
          G.PROC / "lsoa_imd.parquet"]


def stamp():
    out = {}
    for p in INPUTS:
        h = hashlib.sha256()
        with open(p, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        out[p.name] = {"bytes": p.stat().st_size, "sha256": h.hexdigest()[:16]}
    return out


def load_geo(verbose=True):
    """Return the Geo object, building and caching it if necessary."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    want = stamp()
    have = None
    if STAMP.exists():
        try:
            have = json.loads(STAMP.read_text())
        except Exception:                                    # noqa: BLE001
            have = None
    t0 = time.time()
    if GEO_CACHE.exists() and have == want:
        geo = pickle.loads(GEO_CACHE.read_bytes())
        if verbose:
            print(f"geo loaded from code/v2/_cache ({time.time()-t0:.1f}s)")
    else:
        if verbose:
            print("geo cache absent or stale; rebuilding from data/ ...")
        geo = G.Geo()
        GEO_CACHE.write_bytes(pickle.dumps(geo))
        STAMP.write_text(json.dumps(want, indent=1))
        if verbose:
            print(f"geo built and cached ({time.time()-t0:.1f}s)")
    if INT_CACHE.exists():
        geo._intersect = pickle.loads(INT_CACHE.read_bytes())
    return geo


def save_intersect(geo):
    """Persist the district-by-NCA intersection sets once they are computed."""
    if geo._intersect is not None:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        INT_CACHE.write_bytes(pickle.dumps(geo._intersect))


if __name__ == "__main__":
    g = load_geo()
    print(f"  sites in an NCA        {len(g.site_nca)}")
    print(f"  districts with counts  {len(g.centroid_counts)}")
    print(f"  k percentiles          {g.k_percentiles()}")
