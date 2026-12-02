#!/usr/bin/env python3
"""Audit a CSV for blank cells, duplicate rows and inconsistent records.

Uses only the Python standard library. Does not modify the input file.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def audit_csv(path: Path, encoding: str = "utf-8-sig") -> dict:
    with path.open("r", encoding=encoding, newline="") as handle:
        reader = csv.reader(handle)
        try:
            header = next(reader)
        except StopIteration:
            return {
                "file": str(path), "columns": 0, "data_rows": 0,
                "blank_cells_by_column": {}, "duplicate_rows": 0,
                "inconsistent_rows": [], "empty_file": True,
            }

        blank_counts = Counter()
        seen = set()
        duplicate_rows = 0
        inconsistent_rows = []
        data_rows = 0

        for line_number, row in enumerate(reader, start=2):
            data_rows += 1
            if len(row) != len(header):
                inconsistent_rows.append({
                    "line": line_number,
                    "expected_columns": len(header),
                    "actual_columns": len(row),
                })
            for index, name in enumerate(header):
                if index >= len(row) or not row[index].strip():
                    blank_counts[name] += 1
            key = tuple(row)
            if key in seen:
                duplicate_rows += 1
            else:
                seen.add(key)

    return {
        "file": str(path),
        "columns": len(header),
        "column_names": header,
        "data_rows": data_rows,
        "blank_cells_by_column": {
            name: blank_counts[name] for name in header if blank_counts[name]
        },
        "duplicate_rows": duplicate_rows,
        "inconsistent_rows": inconsistent_rows,
        "empty_file": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit CSV data quality without changing the source.")
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--json-out", type=Path, help="Optional path for a JSON report.")
    args = parser.parse_args()

    report = audit_csv(args.csv_file)
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    print(rendered)
    if args.json_out:
        args.json_out.write_text(rendered + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
