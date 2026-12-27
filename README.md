# Orca RFQ Toolkit

An early-stage, dependency-free Python toolkit for checking industrial RFQ line items before importing them into a procurement or quotation system. It is independently developed and uses only synthetic examples.

## Features

- Validate required fields, positive quantities and supported units.
- Normalize common unit aliases without silently converting quantities.
- Detect duplicate line identifiers.
- Export machine-readable JSON with row-specific errors.
- Run entirely locally without API keys.

## Quick start

Requires Python 3.9 or later.

```sh
python rfq.py examples/sample.csv
python rfq.py examples/sample.csv --output report.json
python -m unittest discover -s tests -v
```

CSV columns: `line_id`, `description`, `quantity`, `unit`. The input is not modified. Exact decimal quantities are emitted as strings. Exit codes: 0 = all rows valid; 1 = one or more invalid rows; 2 = input/output or CSV header error.

## Scope

This prototype does not perform OCR, quote pricing, email ingestion or ERP integration. Never upload real customer RFQs to a public issue. Please use redacted or synthetic records in bug reports.

## Roadmap

- Configurable unit aliases and field schemas
- JSON input and additional validation rules
- More representative synthetic cases

Contributions welcome via issues or pull requests. Include a test for behavior changes.

## License

MIT.
