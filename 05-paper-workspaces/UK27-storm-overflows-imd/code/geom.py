"""Minimal polygon machinery for UK27 (the shared venv has no geopandas/shapely).

Loads the ONS LSOA 2011 BGC boundary GeoJSON (already in EPSG:27700) into flat
numpy arrays, caches them as an .npz, and provides:

  load_lsoa_polygons()   -> dict of arrays (codes, bbox, area_m2, ring data)
  assign_points(...)      -> containing-LSOA code for each (easting, northing)

Point-in-polygon is even-odd ray casting, with a coarse 10 km bucket index and a
bounding-box prefilter so 14k points against 34.7k polygons is fast. Holes are
handled by the even-odd rule, which is correct for the ONS rings.

Deterministic, no network.
"""
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
BUCKET_M = 10000.0


def _rings(geom):
    """GeoJSON Polygon / MultiPolygon -> list of coordinate rings."""
    t = geom["type"]
    if t == "Polygon":
        return list(geom["coordinates"])
    if t == "MultiPolygon":
        out = []
        for part in geom["coordinates"]:
            out.extend(part)
        return out
    return []


def build_cache(force=False):
    npz = PROC / "lsoa_geom.npz"
    if npz.exists() and not force:
        return npz
    PROC.mkdir(parents=True, exist_ok=True)
    with open(RAW / "lsoa2011_bgc_27700.geojson") as fh:
        gj = json.load(fh)
    codes, ring_ptr, poly_ptr, xs, ys, areas = [], [0], [0], [], [], []
    for feat in gj["features"]:
        props = {k.lower(): v for k, v in feat["properties"].items()}
        codes.append(props["lsoa11cd"])
        a = 0.0
        for ring in _rings(feat["geometry"]):
            arr = np.asarray(ring, dtype=np.float64)
            if arr.ndim != 2 or len(arr) < 4:
                continue
            x, y = arr[:, 0], arr[:, 1]
            a += 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
            xs.append(x.astype(np.float32))
            ys.append(y.astype(np.float32))
            ring_ptr.append(ring_ptr[-1] + len(arr))
        poly_ptr.append(len(ring_ptr) - 1)
        areas.append(a)
    out = {
        "codes": np.array(codes, dtype=object),
        "x": np.concatenate(xs), "y": np.concatenate(ys),
        "ring_ptr": np.array(ring_ptr, dtype=np.int64),
        "poly_ptr": np.array(poly_ptr, dtype=np.int64),
        "area_m2": np.array(areas, dtype=np.float64),
    }
    np.savez_compressed(npz, **out)
    return npz


def load_lsoa_polygons(force=False):
    npz = build_cache(force)
    z = np.load(npz, allow_pickle=True)
    d = {k: z[k] for k in z.files}
    n = len(d["codes"])
    bbox = np.empty((n, 4), dtype=np.float64)
    for i in range(n):
        r0, r1 = d["poly_ptr"][i], d["poly_ptr"][i + 1]
        s, e = d["ring_ptr"][r0], d["ring_ptr"][r1]
        bbox[i] = (d["x"][s:e].min(), d["y"][s:e].min(),
                   d["x"][s:e].max(), d["y"][s:e].max())
    d["bbox"] = bbox
    return d


def _pip_ring(px, py, rx, ry):
    """Even-odd ray cast of one point against one ring (vectorised)."""
    rx = rx.astype(np.float64)
    ry = ry.astype(np.float64)
    rxj = np.roll(rx, 1)
    ryj = np.roll(ry, 1)
    cross = (ry > py) != (ryj > py)
    if not cross.any():
        return False
    yi, yj = ry[cross], ryj[cross]
    xi, xj = rx[cross], rxj[cross]
    xint = xi + (py - yi) * (xj - xi) / (yj - yi)
    return bool(np.count_nonzero(px < xint) % 2)


def assign_points(poly, east, north):
    """Return an array of containing LSOA codes ('' where no polygon contains
    the point). poly is the dict from load_lsoa_polygons."""
    codes, bbox = poly["codes"], poly["bbox"]
    x, y, ring_ptr, poly_ptr = poly["x"], poly["y"], poly["ring_ptr"], poly["poly_ptr"]

    buckets = defaultdict(list)
    for i in range(len(codes)):
        x0, y0, x1, y1 = bbox[i]
        for bx in range(int(x0 // BUCKET_M), int(x1 // BUCKET_M) + 1):
            for by in range(int(y0 // BUCKET_M), int(y1 // BUCKET_M) + 1):
                buckets[(bx, by)].append(i)

    east = np.asarray(east, dtype=float)
    north = np.asarray(north, dtype=float)
    out = np.array([""] * len(east), dtype=object)
    for k in range(len(east)):
        px, py = east[k], north[k]
        if not np.isfinite(px) or not np.isfinite(py):
            continue
        cands = buckets.get((int(px // BUCKET_M), int(py // BUCKET_M)))
        if not cands:
            continue
        for i in cands:
            x0, y0, x1, y1 = bbox[i]
            if px < x0 or px > x1 or py < y0 or py > y1:
                continue
            hit = False
            for r in range(poly_ptr[i], poly_ptr[i + 1]):
                s, e = ring_ptr[r], ring_ptr[r + 1]
                if _pip_ring(px, py, x[s:e], y[s:e]):
                    hit = not hit
            if hit:
                out[k] = codes[i]
                break
    return out
