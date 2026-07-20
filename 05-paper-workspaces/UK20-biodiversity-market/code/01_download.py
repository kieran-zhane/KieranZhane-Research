"""UK20 / SUS-1  G1 data pull.
Biodiversity Gain Sites Register, Natural England, via the open BNG service API
(https://environment.data.gov.uk/bng).  No key, no login, Open Government Licence v3.0.

Endpoints (reverse-engineered from the public Next.js client, no wall bypassed):
  POST {base}/api/search            body {"term":"","page":1,"resultsPerPage":N}
                                    -> list of {referenceNumber, gridReference,
                                                removalDate, responsibleBodies}
  GET  {base}/api/search/{ref}      -> full site record (habitats baseline +
                                       improvements, allocations, amendments, dates)

Writes data/raw/bng_register_list.json  and  data/raw/bng_sites_full.json
plus a per-record newline JSON for auditing.  Retrieval date 2026-07-20.
"""
import json, time, hashlib, sys, urllib.request, urllib.error
from pathlib import Path

BASE = "https://environment.data.gov.uk/bng"
RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "UK20-BNG-audit/1.0 (research; public-data)"}


def post_json(url, payload, retries=4):
    data = json.dumps(payload).encode()
    for k in range(retries):
        try:
            req = urllib.request.Request(url, data=data, method="POST",
                                         headers={**UA, "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())
        except (urllib.error.URLError, TimeoutError) as e:
            if k == retries - 1:
                raise
            time.sleep(2 * (k + 1))


def get_json(url, retries=4):
    for k in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())
        except (urllib.error.URLError, TimeoutError) as e:
            if k == retries - 1:
                raise
            time.sleep(2 * (k + 1))


def main():
    print("[1] pulling the full register index ...")
    lst = post_json(f"{BASE}/api/search",
                    {"term": "", "page": 1, "resultsPerPage": 1000000})
    print(f"    register index size: {len(lst)} gain sites")
    (RAW / "bng_register_list.json").write_text(json.dumps(lst, indent=1))

    refs = [r["referenceNumber"] for r in lst]
    print(f"[2] pulling {len(refs)} full site records ...")
    full = []
    for i, ref in enumerate(refs, 1):
        rec = get_json(f"{BASE}/api/search/{ref}")
        full.append(rec)
        if i % 25 == 0 or i == len(refs):
            print(f"    {i}/{len(refs)}")
        time.sleep(0.15)  # polite

    out = RAW / "bng_sites_full.json"
    out.write_text(json.dumps(full, indent=1))
    b = out.stat().st_size
    sha = hashlib.sha256(out.read_bytes()).hexdigest()
    print(f"[3] wrote {out.name}: {b} bytes  sha256={sha}")

    lb = RAW / "bng_register_list.json"
    print(f"    wrote {lb.name}: {lb.stat().st_size} bytes  "
          f"sha256={hashlib.sha256(lb.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
