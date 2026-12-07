#!/usr/bin/env python3
"""Zero dependency Python CLI to inspect the US Venture Capital Exempt Offerings and Biotech Rounds GitHub CLI 2026 Wave 42 CSV sample or query the live SpecStream API."""

from __future__ import annotations

import argparse
import csv
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

SAMPLE_CSV = Path(__file__).with_name("sample.csv")
FAMILY_SLUG = "us-sec-form-d-v2-lists"
FULL_DATASET_URL = "https://specstream.ai/data/us-sec-form-d-v2-lists"
API_BASE = "https://api.specstream.ai/v1"


def search_slices(query: str, limit: int = 10) -> dict:
    url = f"{API_BASE}/data/lists/slices/search?" + urllib.parse.urlencode(
        {"family": FAMILY_SLUG, "q": query, "limit": str(limit)}
    )
    req = urllib.request.Request(url, headers={"User-Agent": "SpecStreamCLI/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def query_live_api(query: str, api_key: str) -> dict:
    url = f"{API_BASE}/web-search?" + urllib.parse.urlencode({"q": query, "passages": "true"})
    headers = {"User-Agent": "SpecStreamCLI/1.0", "Accept": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(url, headers=headers, method="GET")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser(description="Inspect the SpecStream sample CSV or query the live SpecStream API.")
    ap.add_argument("--search", default="", help="Case insensitive substring filter across sample columns.")
    ap.add_argument("--catalog-search", default="", help="Keyless search across live SpecStream dataset slices.")
    ap.add_argument("--live-query", default="", help="Run a live web data query via the SpecStream API.")
    ap.add_argument("--limit", type=int, default=10, help="Maximum rows to print.")
    ap.add_argument("--json", action="store_true", help="Output matching rows as JSON.")
    args = ap.parse_args()

    if args.catalog_search:
        print(json.dumps(search_slices(args.catalog_search, args.limit), indent=2, ensure_ascii=False))
        return 0

    if args.live_query:
        api_key = os.environ.get("SPECSTREAM_API_KEY", "").strip()
        if not api_key:
            print("Set SPECSTREAM_API_KEY to run live queries. Get $2 free API credit at https://specstream.ai/app")
            return 1
        print(json.dumps(query_live_api(args.live_query, api_key), indent=2, ensure_ascii=False))
        return 0

    q = args.search.strip().lower()
    with SAMPLE_CSV.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if q:
        rows = [r for r in rows if any(q in (v or "").lower() for v in r.values())]
    rows = rows[: max(1, args.limit)]
    if args.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
    else:
        for r in rows:
            print(r)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
