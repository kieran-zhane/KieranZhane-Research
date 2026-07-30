"""EP-Online (Netherlands national energy-label register) public REST API client.

Documented endpoints, verified live on 2026-07-30:

  base            https://public.ep-online.nl/api/v5
  swagger         https://public.ep-online.nl/swagger/v5/swagger.json
  key self-service https://apikey.ep-online.nl/
  manual          https://www.rvo.nl/sites/default/files/2025-02/
                  handleiding-ep-online-opvragen-van-bestanden.pdf

Authentication is an apiKey security scheme: the raw key is sent in the
``Authorization`` request header with no scheme prefix (no ``Bearer``).

The key is read from the gitignored secrets file at call time. It is never
written into this module, never printed and never logged.

Python only, standard library only, deterministic, polite (a fixed inter-request
delay and an identifying User-Agent).
"""
from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.error
import urllib.request

REPO = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
)
KEY_PATH = os.path.join(REPO, ".secrets", "ep_online_key")

BASE = "https://public.ep-online.nl/api/v5"
UA = "KieranZhane-academic-research/1.0 (PhD data acquisition; kieranzhane@gmail.com)"
DELAY_S = 1.5


def _api_key() -> str:
    """Read the key from the gitignored secrets file. Never log the return value."""
    with open(KEY_PATH, "r", encoding="utf-8") as fh:
        key = fh.read().strip()
    if not key:
        raise RuntimeError(f"empty EP-Online key at {KEY_PATH}")
    return key


def _request(url: str, auth: bool = True, timeout: int = 120):
    req = urllib.request.Request(url)
    req.add_header("User-Agent", UA)
    req.add_header("Accept", "text/plain")
    if auth:
        req.add_header("Authorization", _api_key())
    return req


def get_json(path: str, auth: bool = True):
    """GET an API path, returning (http_status, parsed_json_or_text)."""
    url = path if path.startswith("http") else f"{BASE}{path}"
    try:
        with urllib.request.urlopen(_request(url, auth), timeout=120) as resp:
            body = resp.read().decode("utf-8", "replace")
            status = resp.status
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        status = exc.code
    time.sleep(DELAY_S)
    try:
        return status, json.loads(body)
    except json.JSONDecodeError:
        return status, body


def download_info_total(file_type: str = "csv"):
    """Download info for the latest monthly complete file (totaalbestand)."""
    return get_json(f"/Mutatiebestand/DownloadInfo?fileType={file_type}&xmlVersion=4")


def download_info_mutation(date_iso: str):
    """Download info for the daily mutation file (mutatiebestand) of one date."""
    return get_json(f"/Mutatiebestand/DownloadInfo/{date_iso}")


def fetch_to_file(download_url: str, dest_path: str, chunk: int = 1 << 20) -> dict:
    """Stream a signed downloadUrl to disk. Returns bytes and sha256."""
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    sha = hashlib.sha256()
    total = 0
    req = urllib.request.Request(download_url)
    req.add_header("User-Agent", UA)
    with urllib.request.urlopen(req, timeout=1800) as resp, open(dest_path, "wb") as out:
        while True:
            buf = resp.read(chunk)
            if not buf:
                break
            out.write(buf)
            sha.update(buf)
            total += len(buf)
    time.sleep(DELAY_S)
    return {"path": dest_path, "bytes": total, "sha256": sha.hexdigest()}


def sha256_of(path: str, chunk: int = 1 << 20) -> str:
    sha = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            buf = fh.read(chunk)
            if not buf:
                break
            sha.update(buf)
    return sha.hexdigest()
