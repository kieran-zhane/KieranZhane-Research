"""OSGB36 British National Grid helpers for UK27.

The shared venv has no pyproj / geopandas, so the two geodetic operations this
paper needs are implemented here from the published Ordnance Survey formulae
(OS 'A guide to coordinate systems in Great Britain'):

  ngr_to_en      alphanumeric grid reference -> (easting, northing) in metres
  bng_to_wgs84   BNG easting/northing -> WGS84 latitude/longitude (degrees)

bng_to_wgs84 is validated in code/01_fetch_ancillary.py against the ONS Open
Geography population-weighted-centroid service, which serves the same points in
both EPSG:27700 and EPSG:4326; the check is written to results/geodesy_check.json.

Deterministic, no network, no state.
"""
import math

import numpy as np

# Airy 1830 (OSGB36)
A_AIRY = 6377563.396
B_AIRY = 6356256.909
# WGS84 / GRS80
A_WGS = 6378137.000
B_WGS = 6356752.3141

# National Grid transverse Mercator parameters
F0 = 0.9996012717
LAT0 = math.radians(49.0)
LON0 = math.radians(-2.0)
E0 = 400000.0
N0 = -100000.0

# Helmert OSGB36 -> WGS84 (OS published, ~2 m accuracy)
TX, TY, TZ = 446.448, -125.157, 542.060
S = 20.4894e-6
RX = math.radians(0.1502 / 3600.0)
RY = math.radians(0.2470 / 3600.0)
RZ = math.radians(0.8421 / 3600.0)


def ngr_to_en(ref):
    """Parse an alphanumeric OS grid reference (e.g. 'SP6419046470') to
    (easting, northing) in metres. Returns None on any malformation.

    Identical to the Stage-0 implementation (code/00_stage0.py) so the G2
    panel reproduces the Stage-0 parse rates exactly.
    """
    if ref is None:
        return None
    s = str(ref).strip().upper().replace(" ", "")
    if len(s) < 2 or not s[0].isalpha() or not s[1].isalpha():
        return None
    l1 = ord(s[0]) - ord("A")
    l2 = ord(s[1]) - ord("A")
    if l1 > 7:  # skip 'I'
        l1 -= 1
    if l2 > 7:
        l2 -= 1
    e100 = ((l1 - 2) % 5) * 5 + (l2 % 5)
    n100 = (19 - (l1 // 5) * 5) - (l2 // 5)
    if e100 < 0 or n100 < 0:
        return None
    rest = s[2:]
    if not rest:
        return e100 * 100000, n100 * 100000
    if not rest.isdigit() or len(rest) % 2 != 0:
        return None
    half = len(rest) // 2
    if half > 5:
        return None
    de = int(rest[:half]) * (10 ** (5 - half))
    dn = int(rest[half:]) * (10 ** (5 - half))
    return e100 * 100000 + de, n100 * 100000 + dn


def _bng_to_osgb36_latlon(east, north):
    """Inverse transverse Mercator on the Airy 1830 ellipsoid. Vectorised."""
    east = np.asarray(east, dtype=float)
    north = np.asarray(north, dtype=float)
    a, b = A_AIRY, B_AIRY
    e2 = (a * a - b * b) / (a * a)
    n = (a - b) / (a + b)
    n2, n3 = n * n, n * n * n

    lat = LAT0 + (north - N0) / (a * F0)
    m = np.zeros_like(lat)
    for _ in range(64):
        dl = lat - LAT0
        sl = lat + LAT0
        m = b * F0 * (
            (1 + n + 1.25 * n2 + 1.25 * n3) * dl
            - (3 * n + 3 * n2 + 2.625 * n3) * np.sin(dl) * np.cos(sl)
            + (1.875 * n2 + 1.875 * n3) * np.sin(2 * dl) * np.cos(2 * sl)
            - (35.0 / 24.0) * n3 * np.sin(3 * dl) * np.cos(3 * sl)
        )
        resid = north - N0 - m
        if np.all(np.abs(resid) < 1e-6):
            break
        lat = lat + resid / (a * F0)

    sin_lat = np.sin(lat)
    nu = a * F0 / np.sqrt(1 - e2 * sin_lat ** 2)
    rho = a * F0 * (1 - e2) / (1 - e2 * sin_lat ** 2) ** 1.5
    eta2 = nu / rho - 1

    tl = np.tan(lat)
    tl2, tl4, tl6 = tl ** 2, tl ** 4, tl ** 6
    sec = 1.0 / np.cos(lat)
    de = east - E0

    vii = tl / (2 * rho * nu)
    viii = tl / (24 * rho * nu ** 3) * (5 + 3 * tl2 + eta2 - 9 * tl2 * eta2)
    ix = tl / (720 * rho * nu ** 5) * (61 + 90 * tl2 + 45 * tl4)
    x = sec / nu
    xi = sec / (6 * nu ** 3) * (nu / rho + 2 * tl2)
    xii = sec / (120 * nu ** 5) * (5 + 28 * tl2 + 24 * tl4)
    xiia = sec / (5040 * nu ** 7) * (61 + 662 * tl2 + 1320 * tl4 + 720 * tl6)

    out_lat = lat - vii * de ** 2 + viii * de ** 4 - ix * de ** 6
    out_lon = LON0 + x * de - xi * de ** 3 + xii * de ** 5 - xiia * de ** 7
    return out_lat, out_lon


def _latlon_to_xyz(lat, lon, h, a, b):
    e2 = (a * a - b * b) / (a * a)
    nu = a / np.sqrt(1 - e2 * np.sin(lat) ** 2)
    x = (nu + h) * np.cos(lat) * np.cos(lon)
    y = (nu + h) * np.cos(lat) * np.sin(lon)
    z = ((1 - e2) * nu + h) * np.sin(lat)
    return x, y, z


def _xyz_to_latlon(x, y, z, a, b):
    e2 = (a * a - b * b) / (a * a)
    p = np.sqrt(x * x + y * y)
    lat = np.arctan2(z, p * (1 - e2))
    for _ in range(24):
        nu = a / np.sqrt(1 - e2 * np.sin(lat) ** 2)
        lat_new = np.arctan2(z + e2 * nu * np.sin(lat), p)
        if np.all(np.abs(lat_new - lat) < 1e-13):
            lat = lat_new
            break
        lat = lat_new
    lon = np.arctan2(y, x)
    return lat, lon


def bng_to_wgs84(east, north):
    """BNG easting/northing (metres) -> (lat_deg, lon_deg) on WGS84."""
    lat36, lon36 = _bng_to_osgb36_latlon(east, north)
    x, y, z = _latlon_to_xyz(lat36, lon36, 0.0, A_AIRY, B_AIRY)
    xw = TX + (1 + S) * x - RZ * y + RY * z
    yw = TY + RZ * x + (1 + S) * y - RX * z
    zw = TZ - RY * x + RX * y + (1 + S) * z
    latw, lonw = _xyz_to_latlon(xw, yw, zw, A_WGS, B_WGS)
    return np.degrees(latw), np.degrees(lonw)
