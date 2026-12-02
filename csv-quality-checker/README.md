# CSV Quality Checker

A small, dependency-free Python utility that audits a CSV before it enters a reporting or data-processing workflow.

## What it checks

- Number of columns and data rows
- Blank or missing cells by column
- Exact duplicate rows
- Rows with a different number of fields than the header

It prints a JSON report and can optionally save that report to a file. The input CSV is never modified.

## Requirements

- Python 3.9+
- No third-party packages

## Run

```bash
python csv_quality.py sample.csv
python csv_quality.py sample.csv --json-out quality-report.json
```

## Example report

```json
{
  "file": "sample.csv",
  "columns": 3,
  "column_names": ["invoice_id", "vendor", "amount"],
  "data_rows": 4,
  "blank_cells_by_column": {"vendor": 1},
  "duplicate_rows": 1,
  "inconsistent_rows": [],
  "empty_file": false
}
```

## Limitations

- Duplicate detection is exact row matching; it does not infer near-duplicates.
- CSV dialect is expected to be comma-delimited with a header row.
- The tool reports quality issues but does not guess how missing values should be repaired.
- It is a small portfolio demonstration, not a substitute for domain-specific validation.

## Why this exists

A useful data pipeline should identify obvious input problems before silently producing a polished but unreliable spreadsheet. This tool makes a few common problems visible with a simple, reproducible report.
