# Freddie Mac SFLLD ingestion (`gse_freddie.py`)

Turns a **licensed** Freddie Mac Single-Family Loan-Level Dataset (SFLLD)
download into the modelling frame the shared conformal-credit library expects
(`README.md` → *Data-adapter contract*): numeric origination features **X** +
binary **`default`** label **D** + a **`regime`/`date`** column on the
`splits.py` taxonomy. It also emits discrete-time **person-period** rows for the
survival arm (`survival.py`).

> **This module downloads nothing and touches no account.** You register with
> Freddie Clarity and download the files yourself (see `../docs/DATA-ACCESS.md`
> §2.1). The parser is pinned to Freddie's **published** file layout and was
> unit-tested only against a synthetic fixture — **validate it against Freddie's
> real sample file on first use** (checklist at the bottom).

> **Licence discipline.** GSE loan-level rows may never be committed or
> redistributed (Freddie Terms of Use). The input directory below is gitignored;
> this adapter reads it locally and returns an in-memory frame only.

---

## 1. Where to put the files

Place your download here (already gitignored — see `../.gitignore`):

```
_shared-credit-data/data/raw/gse-freddie/
```

Accepted, straight from Clarity (no renaming, no unzip needed):

| what you downloaded | file names it looks for |
|---|---|
| Standard, by origination year (zipped) | `historical_data_YYYYQn.zip` (contains both txts) |
| Standard, unzipped | `historical_data_YYYYQn.txt` (orig) + `historical_data_time_YYYYQn.txt` (perf) |
| Sample files | `sample_YYYY.zip` → `sample_orig_YYYY.txt` + `sample_svcg_YYYY.txt` |
| Non-Standard | `historical_data_excl_YYYYQn.txt` + `historical_data_excl_time_YYYYQn.txt` |

Files are paired automatically by origination quarter; zips are read in place.

## 2. The command to run

From the `code/` directory, using the shared venv:

```bash
cd _shared-credit-data/code

# loan-level modelling frame (the data-adapter contract)
../.venv/bin/python - <<'PY'
import gse_freddie as gf, data
frame = gf.load_freddie_frame()                 # discovers + parses + builds
X, y, feats = data.frame_to_xy(frame)           # -> arrays for the CP stack
print("frame:", frame.shape, "| X:", X.shape, "| default rate:", round(y.mean(), 4))
print("regimes:", dict(frame[data.REGIME_COL].value_counts().sort_index()))
PY
```

`frame` drops straight into every consumer — `models.fit_pd_model`,
`conformal.SplitConformal`, `metrics.group_coverage`, and
`splits.regime_ordered_split(frame, date_col="date", boundary=<YYYYMM>)`.

**Survival arm** (discrete-time person-period rows, default = loan-**years**):

```bash
../.venv/bin/python - <<'PY'
import gse_freddie as gf, survival
out = gf.load_freddie_frame(person_period=True, period_months=12)
pp, loans, feats, H = out["person_period"], out["loans"], out["feature_names"], out["horizon"]
m = survival.PooledLogisticHazard(horizon=H).fit(pp[feats].to_numpy(),
        pp["period"].to_numpy(), pp["event"].to_numpy())
lpd = m.lifetime_pd(loans[feats].to_numpy())    # lifetime PD per loan
PY
```

Useful overrides (pass through `load_freddie_frame(...)`): `regime_bins=`,
`zb_codes=`, `d180_status=`, `numeric_features=`, `period_months=`,
`raw_dir=`, `keep_diagnostics=True` (adds `ever_d180`, `credit_event_zb`,
`terminal_zb`, `default_period`, …).

## 3. Verify the parser against the fixture (no real data needed)

```bash
../.venv/bin/python tests/test_gse_freddie.py
```

Expected: `10/10 tests passed`, then a report with **frame (6, 21)**, **X (6, 10)**,
**default rate 0.500 (3/6)**, regimes `gfc / covid_forbearance / rate_shock`,
**17 person-period rows, 3 events**. Regenerate the fixtures with
`../.venv/bin/python tests/_gen_fixtures.py`.

---

## 4. The default definition used (D)

A loan is `default = 1` iff it EVER experiences a credit event:

1. **D180** — `Current Loan Delinquency Status` reaches **≥ 6** at any monthly
   performance record. Freddie's own FAQ (Jan 2026, Q51) states a status of **6**
   corresponds to **D180–D210** (180–209 days past due, MBA method), so ≥ 6 ==
   ever 180+ days delinquent. `RA` (REO Acquisition) in that field also counts.
2. **Credit-event Zero Balance Code** at termination in `DEFAULT_ZB_CODES`,
   default **`{02, 03, 09}`** = Third-Party Sale, Short Sale/Charge-Off, REO
   Disposition (Freddie FAQ Q58/Q59 groups 02/03/09 as the loss/disposition
   codes).

Non-default (`0`): still performing; voluntary prepay `01`; matured; whole-loan
sale `15`; RPL securitization `16`; 90/120/150-day delinquency that cures
without ever hitting 180.

**Code `06` note.** The task brief said "03/06/09". **`06` is not a Freddie
SFLLD code** — Freddie uses `96` for *Defect prior to other termination event*;
`06` is the **Fannie Mae** "Repurchase" convention. So `06` is not in the
Freddie default set. To also treat repurchases/defects as default, pass
`zb_codes={"02","03","09","96"}`; if you reuse this logic for a Fannie frame,
add `06`.

**Sources.**
- File layout & data dictionary, delimiter, delinquency/ZB codes: **Freddie Mac
  SFLLD General User Guide, January 2026** —
  <https://www.freddiemac.com/fmac-resources/research/pdf/user_guide.pdf>
  (landing: <https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset>;
  layout xlsx: `.../fmac-resources/research/pdf/file_layout.xlsx`).
- D180 = status 6, and the 02/03/09 loss/disposition grouping: **SFLLD FAQ,
  January 2026, Q51 / Q58 / Q59** —
  <https://www.freddiemac.com/fmac-resources/research/pdf/faq.pdf>.

## 5. The regime cut-offs used (`regime` / `date`)

`date` = the loan's **origination YYYYMM** (from the vintage encoded in the Loan
Sequence Number `PYYQn…`, quarter's first month). `regime` = origination **year**
binned by `DEFAULT_REGIME_BINS`:

| origination years | `regime` | rationale |
|---|---|---|
| 1999–2004 | `pre_gfc` | calm pre-crisis book |
| **2005–2008** | **`gfc`** | crisis-vintage cohorts (defaulted heavily through the 2007–2009 NBER recession) |
| 2009–2019 | `post_gfc_calm` | recovery / low-rate era |
| **2020–2021** | **`covid_forbearance`** | pandemic + CARES-Act forbearance |
| **2022–2024** | **`rate_shock`** | Fed hiking cycle from Mar-2022 |
| 2025+ | `post_rate_shock` | tail |

These macro windows are an **analyst choice** — Freddie does **not** publish a
regime taxonomy — chosen to match the paper's three named regimes (GFC /
COVID+forbearance / 2022–24 rate shock). Override with
`regime_bins=[(lo, hi, "name"), …]`. The split is by *origination vintage*; a
cohort's realised default is observed over its whole performance history.
(Alternative framing — regime by the *performance month* a default occurs in —
is available by re-binning `default_period` from `keep_diagnostics=True`.)

---

## 6. MUST-VERIFY checklist against the real sample file (first real run)

The parser is built to the **published spec**, not to real bytes. Before
trusting any number, download one real Freddie **sample** file and confirm:

- [ ] **Delimiter** is `|` and there is **no header row** (guide says removed; a
      stray header is auto-skipped, but confirm the sniff didn't eat a data row).
- [ ] **Column count** is exactly **32 / 32** (origination / performance). A
      different width raises `ValueError` — it means a legacy or newer release
      layout; re-pin `ORIGINATION_COLUMNS` / `PERFORMANCE_COLUMNS` from the
      matching `file_layout.xlsx`. (Older pre-2016 files had fewer columns.)
- [ ] **Column ORDER** matches `ORIGINATION_COLUMNS` / `PERFORMANCE_COLUMNS`
      field-by-field against the `file_layout.xlsx` for your release.
- [ ] **Missing-value sentinels** behave: credit score `9999`, MI% `999`,
      LTV/CLTV/DTI `999`, units `99`, borrowers `99` → NaN (see
      `ORIG_NUMERIC_SENTINELS`); blank/space fields → NA.
- [ ] **Current Loan Delinquency Status** values seen in the real file are all
      handled: numerics `0,1,2,3,…`, `RA`, and any **`XX` / space** (unknown) —
      unknowns become NaN (do not silently count as D180). Confirm the real max
      status coding and that `≥ 6` is the intended D180 cut for your release.
- [ ] **Zero Balance Codes** present in the real file are exactly
      `{01,02,03,09,15,16,96}`; confirm none are zero-stripped (`'9'` vs `'09'`)
      and that your default set `{02,03,09}` is the credit-event set you want.
- [ ] **Loan Sequence Number** parses to the right vintage (`F05Q1…` → 2005 Q1);
      spot-check that `date`/`regime` land in the expected quarter.
- [ ] **Default rate** on the real sample is macro-plausible per vintage (e.g.
      2007–2008 GFC cohorts materially higher than 2012–2015). A ~0 or ~1 rate
      means a parsing/definition bug, not a finding.
