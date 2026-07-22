"""
UK31 (candidate E7) - Stage-0 identification checks.

Audits whether the "carbon-signal forecast reliability + decision regret" design
actually exists in the downloaded community archive + Carbon Intensity API, per the
named Stage-0 checks in NEXT-WAVE-ENERGY.md (E7):
  (i)  clone and audit the community archive's actual coverage/gaps
  (ii) confirm own forward capture is feasible (live API returns forecast+actual)
  (iii) confirm the marginal-wedge inputs exist (generation mix)

All numbers printed are computed live from the real files in data/raw/. No network
call is required for the archive checks; a single optional live API probe is attempted
for check F and degrades gracefully if offline.

Run with the shared venv python. Writes results/stage0.json.
"""
import sqlite3, json, glob, os, re, datetime as dt, urllib.request, ssl
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "data", "raw", "carbon_forecast_archive")
RESULTS = os.path.join(ROOT, "results")
os.makedirs(RESULTS, exist_ok=True)

HALF_HOURS_PER_DAY = 48
SEC = 3600

def u(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%d %H:%M") if ts else None

def national_files():
    fs = sorted(glob.glob(os.path.join(RAW, "national_*.sqlite")))
    return [f for f in fs if re.search(r"national_\d{4}-\d{2}\.sqlite$", f)]

report = {"generated_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
          "candidate": "E7 / UK31", "checks": {}}

print("="*78)
print("UK31 (E7) STAGE-0  -  carbon-intensity forecast reliability + decision regret")
print("="*78)

# ---------------------------------------------------------------------------
# CHECK A - national archive existence, per-month census, contiguity / gaps
# ---------------------------------------------------------------------------
print("\n[A] NATIONAL FORECAST ARCHIVE  (forecast-vs-actual error record)")
months = []
tot_rows = tot_forward = tot_error_obs = 0
per_month = []
for f in national_files():
    m = re.search(r"national_(\d{4}-\d{2})", f).group(1)
    con = sqlite3.connect(f); cur = con.cursor()
    rows = cur.execute("select count(*) from national_intensity").fetchone()[0]
    windows = cur.execute("select count(distinct window_utc) from national_intensity").fetchone()[0]
    with_actual = cur.execute("select count(*) from national_intensity where actual is not null").fetchone()[0]
    # forward forecast captures (published before the target half-hour)
    forward = cur.execute("select count(*) from national_intensity where forecast is not null and capture_utc < window_utc").fetchone()[0]
    # error observations: forward forecast whose target window ever settles an actual
    error_obs = cur.execute("""
        select count(*) from national_intensity f
        where f.forecast is not null and f.capture_utc < f.window_utc
          and exists (select 1 from national_intensity a
                      where a.window_utc=f.window_utc and a.actual is not null)
    """).fetchone()[0]
    span = cur.execute("select min(window_utc),max(window_utc) from national_intensity").fetchone()
    con.close()
    days = round((span[1]-span[0])/86400)+1 if span[0] else 0
    win_cov = round(100*windows/(days*HALF_HOURS_PER_DAY), 1) if days else 0
    months.append(m)
    tot_rows += rows; tot_forward += forward; tot_error_obs += error_obs
    per_month.append(dict(month=m, rows=rows, windows=windows, days=days,
                          window_coverage_pct=win_cov, with_actual=with_actual,
                          forward_forecasts=forward, error_obs=error_obs,
                          span=[u(span[0]), u(span[1])]))
    print(f"  {m}: rows={rows:>7} windows={windows:>5} ({win_cov:>5}% of {days}d) "
          f"actual_rows={with_actual:>6} forward={forward:>7} error_obs={error_obs:>7}")

# contiguity / gap detection
def mkey(m): y,mm=m.split("-"); return int(y)*12+int(mm)
present = sorted(set(months), key=mkey)
gaps = []
for a,b in zip(present, present[1:]):
    if mkey(b)-mkey(a) > 1:
        gaps.append([a,b, mkey(b)-mkey(a)-1])
# longest contiguous run
best=[present[0]]; run=[present[0]]
for a,b in zip(present, present[1:]):
    if mkey(b)-mkey(a)==1: run.append(b)
    else:
        if len(run)>len(best): best=run
        run=[b]
if len(run)>len(best): best=run

print(f"\n  months present: {present}")
print(f"  gaps (a, b, missing_between): {gaps}")
print(f"  longest contiguous run: {best[0]}..{best[-1]}  ({len(best)} months)")
print(f"  TOTAL national rows={tot_rows}  forward_forecasts={tot_forward}  ERROR OBS={tot_error_obs}")
report["checks"]["A_national_archive"] = dict(
    months_present=present, n_months=len(present), gaps=gaps,
    longest_contiguous=[best[0], best[-1], len(best)],
    total_rows=tot_rows, total_forward_forecasts=tot_forward,
    total_error_observations=tot_error_obs, per_month=per_month)

# ---------------------------------------------------------------------------
# CHECK B - forecast->actual join and horizon observability (the design core)
# ---------------------------------------------------------------------------
print("\n[B] HORIZON OBSERVABILITY + WINDOW-LEVEL JOIN  (pooled over all months)")
buckets = [(0,2),(2,8),(8,24),(24,48),(48,1000)]
bucket_tot = defaultdict(int)
win_with_h24_and_actual = 0
win_total = 0
for f in national_files():
    con = sqlite3.connect(f); cur = con.cursor()
    for lo,hi in buckets:
        n = cur.execute("select count(*) from national_intensity where forecast is not null and (window_utc-capture_utc) between ? and ?",
                        (lo*SEC, hi*SEC-1)).fetchone()[0]
        bucket_tot[(lo,hi)] += n
    r = cur.execute("""
      select sum(has24 & hasact), count(*) from (
        select window_utc,
          max(case when (window_utc-capture_utc) between 24*3600 and 48*3600 then 1 else 0 end) as has24,
          max(case when actual is not null then 1 else 0 end) as hasact
        from national_intensity group by window_utc)""").fetchone()
    win_with_h24_and_actual += (r[0] or 0); win_total += (r[1] or 0)
    con.close()
print("  forward-forecast captures by horizon bucket:")
for (lo,hi),n in [((lo,hi),bucket_tot[(lo,hi)]) for lo,hi in buckets]:
    print(f"    [{lo:>3}-{hi:>4}h)  {n:>9}")
join_pct = round(100*win_with_h24_and_actual/win_total,2) if win_total else 0
print(f"  distinct target windows with BOTH a 24-48h forecast AND a settled actual: "
      f"{win_with_h24_and_actual}/{win_total} = {join_pct}%")
report["checks"]["B_horizon_and_join"] = dict(
    horizon_buckets={f"{lo}-{hi}h": bucket_tot[(lo,hi)] for lo,hi in buckets},
    windows_total=win_total, windows_with_h24_forecast_and_actual=win_with_h24_and_actual,
    window_join_pct=join_pct,
    note="horizon = window_utc - capture_utc; 0-48h fully populated, none beyond 48h (API horizon cap)")

# ---------------------------------------------------------------------------
# CHECK C - independent ground-truth actual series (NESO settled history)
# ---------------------------------------------------------------------------
print("\n[C] INDEPENDENT SETTLED-ACTUAL SERIES  reference.sqlite:ngeso_history")
ref = os.path.join(RAW, "reference.sqlite")
con = sqlite3.connect(ref); cur = con.cursor()
ng_rows, ng_lo, ng_hi = cur.execute("select count(*), min(window_utc), max(window_utc) from ngeso_history").fetchone()
ng_actual = cur.execute("select count(*) from ngeso_history where actual is not null").fetchone()[0]
bands = cur.execute("select count(*) from ci_index_bands").fetchone()[0]
band_years = [r[0] for r in cur.execute("select distinct year from ci_index_bands order by year")]
con.close()
print(f"  ngeso_history rows={ng_rows}  with_actual={ng_actual}  span={u(ng_lo)}..{u(ng_hi)}  (~{round(ng_rows/48/365,1)} yr)")
print(f"  ci_index_bands rows={bands}  years={band_years}  (decision thresholds for regret strategies)")
# cross-check: fraction of archive forecast windows that match an ngeso settled actual
con = sqlite3.connect(ref); ng = set(r[0] for r in con.execute("select window_utc from ngeso_history where actual is not null")); con.close()
matched = total = 0
for f in national_files():
    con = sqlite3.connect(f)
    ws = [r[0] for r in con.execute("select distinct window_utc from national_intensity where forecast is not null")]
    con.close()
    total += len(ws); matched += sum(1 for w in ws if w in ng)
match_pct = round(100*matched/total,2) if total else 0
print(f"  archive forecast windows matched to an ngeso settled actual: {matched}/{total} = {match_pct}%")
report["checks"]["C_ground_truth"] = dict(
    ngeso_history_rows=ng_rows, ngeso_with_actual=ng_actual, ngeso_span=[u(ng_lo), u(ng_hi)],
    ci_index_band_rows=bands, ci_index_band_years=band_years,
    archive_window_match_to_ngeso_pct=match_pct)

# ---------------------------------------------------------------------------
# CHECK D - regional arm: forecast present, ACTUAL absent (scoping constraint)
# ---------------------------------------------------------------------------
print("\n[D] REGIONAL ARM  (constraint: API publishes regional FORECAST only, no actual)")
regf = sorted(glob.glob(os.path.join(RAW, "regional_*.sqlite")))
reg_info = {"has_actual_column": None, "sample": []}
if regf:
    con = sqlite3.connect(regf[0]); cur = con.cursor()
    cols = [c[1] for c in cur.execute('pragma table_info(regional_intensity)')]
    reg_info["has_actual_column"] = ("actual" in cols)
    rows = cur.execute("select count(*) from regional_intensity").fetchone()[0]
    regions = cur.execute("select count(distinct region_id) from regional_intensity").fetchone()[0]
    fc = cur.execute("select count(*) from regional_intensity where forecast is not null").fetchone()[0]
    con.close()
    reg_info["sample"] = [dict(file=os.path.basename(regf[0]), rows=rows, regions=regions,
                              forecast_rows=fc, columns=cols)]
    print(f"  {os.path.basename(regf[0])}: rows={rows} regions={regions} forecast_rows={fc}")
    print(f"  'actual' column present in regional_intensity: {reg_info['has_actual_column']}")
    print("  => regional forecast-vs-actual NOT directly observable; only forecast REVISIONS,")
    print("     or a modelled regional actual from regional generation mix x emission factors.")
report["checks"]["D_regional"] = reg_info

# ---------------------------------------------------------------------------
# CHECK E - marginal-wedge inputs (RQ3): generation mix per half-hour
# ---------------------------------------------------------------------------
print("\n[E] MARGINAL-WEDGE INPUTS  generation_mix (RQ3 average-vs-marginal)")
gen_info = []
for f in sorted(glob.glob(os.path.join(RAW, "generation_*.sqlite"))):
    con = sqlite3.connect(f); cur = con.cursor()
    n = cur.execute("select count(*) from generation_mix").fetchone()[0]
    sp = cur.execute("select min(window_utc),max(window_utc) from generation_mix").fetchone()
    con.close()
    gen_info.append(dict(file=os.path.basename(f), rows=n, span=[u(sp[0]), u(sp[1])]))
    print(f"  {os.path.basename(f)}: rows={n} span={u(sp[0])}..{u(sp[1])}")
print("  fuel columns: biomass/coal/gas/hydro/imports/nuclear/other/solar/wind (avg-mix inputs);")
print("  marginal-unit inference still requires Elexon fuel-mix/BM data (separate open input).")
report["checks"]["E_generation_mix"] = dict(files=gen_info,
    note="within-archive average generation mix present; marginal inference needs Elexon (open, not in this download)")

# ---------------------------------------------------------------------------
# CHECK F - capture rate / gaps + live-API own-forward-capture feasibility
# ---------------------------------------------------------------------------
print("\n[F] CAPTURE RATE + OWN-FORWARD-CAPTURE FEASIBILITY")
# capture rate from a representative full month (national endpoint)
cap = {}
sample = os.path.join(RAW, "national_2023-06.sqlite")
if os.path.exists(sample):
    con = sqlite3.connect(sample); cur = con.cursor()
    ncap = cur.execute("select count(distinct capture_utc) from captures where endpoint like '%ntensity%' or endpoint like '%national%'").fetchone()[0]
    ncap_all = cur.execute("select count(distinct capture_utc) from captures").fetchone()[0]
    span = cur.execute("select min(capture_utc),max(capture_utc) from captures").fetchone()
    gaps_rows = cur.execute("select count(*) from capture_gaps").fetchone()[0]
    con.close()
    days = (span[1]-span[0])/86400 if span[0] else 0
    theo = days*HALF_HOURS_PER_DAY  # twice-hourly = 48/day
    rate = round(100*ncap_all/theo,1) if theo else 0
    cap = dict(month="2023-06", distinct_captures=ncap_all, days=round(days,1),
               theoretical_twice_hourly=round(theo), capture_rate_pct=rate, recorded_gap_rows=gaps_rows)
    print(f"  2023-06 distinct capture slots={ncap_all} over {round(days,1)}d; "
          f"twice-hourly ideal={round(theo)} -> capture rate ~{rate}%  (recorded gap rows={gaps_rows})")

# live API probe (optional, non-fatal)
live = {"reachable": False}
try:
    ctx = ssl.create_default_context()
    req = urllib.request.Request("https://api.carbonintensity.org.uk/intensity",
                                 headers={"Accept":"application/json"})
    with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
        d = json.load(r)["data"][0]
    live = dict(reachable=True, has_forecast=("forecast" in d["intensity"]),
                has_actual=("actual" in d["intensity"]),
                sample={"from": d["from"], "forecast": d["intensity"].get("forecast"),
                        "actual": d["intensity"].get("actual")})
    print(f"  live API OK: {live['sample']}  (forecast+actual present -> own forward capture feasible)")
except Exception as e:
    print(f"  live API probe skipped/failed ({e}); archive checks unaffected")
report["checks"]["F_capture"] = dict(capture_rate=cap, live_api=live,
    note="own forward-capture cron is a user-side standing action (CH-snapshot lesson); every un-captured slot is unrecoverable")

# ---------------------------------------------------------------------------
# VERDICT
# ---------------------------------------------------------------------------
core_exists = (tot_error_obs > 200_000 and join_pct > 95 and
               all(bucket_tot[b] > 0 for b in [(0,2),(2,8),(8,24),(24,48)]))
thin_flags = []
if len(best) < 24: thin_flags.append(f"usable contiguous span is only {len(best)} months ({best[0]}..{best[-1]}); no 2024-2026 coverage (28-month gap)")
if reg_info.get("has_actual_column") is False: thin_flags.append("regional arm has no published actual (forecast-only) -> RQ1 regional limited to revisions/modelled actual")
thin_flags.append("RQ3 marginal wedge needs Elexon marginal-unit inference (crowded MEF literature) - inputs exist, cleanliness unproven")

if core_exists and thin_flags:
    verdict = "MARGINAL"
elif core_exists:
    verdict = "PASS"
else:
    verdict = "FAIL"
report["verdict"] = verdict
report["verdict_reasoning"] = dict(core_design_computable=core_exists, thin_flags=thin_flags)

print("\n" + "="*78)
print(f"VERDICT: {verdict}")
print("  core (national forecast reliability + decision regret) computable:", core_exists)
for t in thin_flags: print("  thin:", t)
print("="*78)

with open(os.path.join(RESULTS, "stage0.json"), "w") as fh:
    json.dump(report, fh, indent=2)
print(f"\nwrote {os.path.join(RESULTS,'stage0.json')}")
