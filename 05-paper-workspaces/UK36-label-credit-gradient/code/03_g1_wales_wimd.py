# UK36 G1: WIMD 2019 for the 22 Welsh LAs. Parses the gov.wales ODS (index and
# domain ranks by LSOA; no odfpy in the venv, so the OpenDocument zip is read
# with the standard library via UK16's odsread helper) and builds an LA
# composite: mean WIMD rank percentile and share of LSOAs in the most deprived
# Wales-wide quintile. The E&W conditioning variable in G2 is the within-nation
# deprivation percentile, so IMD (England) and WIMD (Wales) are never compared
# across the border, only within it. LA names are mapped to W06 codes via the
# census TS054 LA list on disk.

import json
import sys
import unicodedata
import re
from pathlib import Path

import pandas as pd

W = Path(__file__).resolve().parent.parent
ROOT = W.parent
sys.path.insert(0, str(ROOT / "UK16-arrears-without-possessions" / "code"))
from odsread import ods_grid  # noqa: E402

RAW = W / "data" / "raw"
PROC = W / "data" / "processed"
RES = W / "results"


def norm(s):
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", s.lower())


g = ods_grid(RAW / "wales/wimd2019_index_domain_ranks_by_small_area.ods", "WIMD_2019_ranks")
hdr_i = next(i for i, r in enumerate(g) if r and r[0] == "LSOA code")
recs = []
for r in g[hdr_i + 1:]:
    if not r or not str(r[0]).startswith("W01"):
        continue
    recs.append({"lsoa": r[0], "la_name": r[2], "wimd_rank": float(r[3])})
wimd = pd.DataFrame(recs)
n = len(wimd)
wimd["pctile"] = wimd.wimd_rank / n           # low = deprived
wimd["most_deprived_q"] = (wimd.wimd_rank <= n / 5).astype(int)
la = (wimd.groupby("la_name")
      .agg(mean_rank_pct=("pctile", "mean"),
           share_lsoa_most_deprived_quintile=("most_deprived_q", "mean"),
           n_lsoa=("lsoa", "size"))
      .reset_index())

# map Welsh LA names to W06 codes using the census TS054 file already on disk
hh = pd.read_csv(ROOT / "UK16-arrears-without-possessions/data/raw/census2021-ts054/census2021-ts054-ltla.csv")
code_col = "geography code"
name_col = "geography"
lookup = {norm(r[name_col]): r[code_col] for _, r in hh.iterrows()
          if str(r[code_col]).startswith("W")}
alias = {"rhonddacynontaf": "rhonddacynontaff"}  # census spells it with two fs
la["la_code"] = la.la_name.map(lambda s: lookup.get(alias.get(norm(s), norm(s))))
unmatched = la[la.la_code.isna()].la_name.tolist()

la.to_csv(PROC / "wales_wimd_la_composite.csv", index=False)
out = {
    "paper": "UK36", "step": "g1_wales_wimd",
    "lsoas": n, "welsh_las": int(len(la)),
    "las_matched_to_W06_code": int(la.la_code.notna().sum()),
    "unmatched_la_names": unmatched,
    "source": "gov.wales WIMD 2019 index and domain ranks by small area (ODS, OGL v3)",
}
RES.mkdir(exist_ok=True)
json.dump(out, open(RES / "g1_wales.json", "w"), indent=2, ensure_ascii=False)
print(out)
