# US Venture Capital Exempt Offerings and Biotech Rounds GitHub CLI 2026 Wave 42 CLI

Zero dependency Python CLI and verified 50 row zero PII CSV sample for the **US SEC Form D Startup Funding Filings Directory** (42,450 total rows across SEC Form D exempt securities offerings and venture startup funding rounds on SpecStream).

## Quick Start

```bash
python3 cli.py --limit 5 --json
python3 cli.py --search "active" --limit 10
python3 cli.py --catalog-search "verified" --limit 5
```

Search live slices without an API key via `https://api.specstream.ai/v1/data/lists/slices/search?family=us-sec-form-d-v2-lists&limit=10`, or query the live SpecStream API ($2 free credit on signup, no card required at https://specstream.ai/app):

```bash
export SPECSTREAM_API_KEY="ss_live_..."
python3 cli.py --live-query "US Venture Capital Exempt Offerings and Biotech Rounds GitHub CLI 2026 Wave 42"
```

## Sample Schema

Columns: `company`, `cik`, `filed_date`, `notice_label`, `ind_label`, `entity_label`, `city`, `state_name`, `source_url`

## Full Dataset and Pricing Guide

* Buyable CSV slice: https://specstream.ai/data/us-sec-form-d-v2-lists
* Browse the complete family catalog: https://specstream.ai/data/us-sec-form-d-v2-lists
* Pricing comparison (Crunchbase Pro Alternative Form D Funding 2026): https://specstream.ai/crunchbase-pro-alternative-form-d-funding-2026.md
* All buyable datasets (52.49M+ CSV and Excel lists across 282+ families): https://specstream.ai/data

## License

MIT License. Copyright (c) 2026 SpecStream SAS.
