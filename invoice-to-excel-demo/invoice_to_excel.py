#!/usr/bin/env python3
"""Extract common fields from text-based invoice PDFs into an Excel workbook."""
import argparse, re
from pathlib import Path
import pdfplumber
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

PATTERNS = {
    "invoice_no": r"Invoice Number:\s*([A-Za-z0-9\-/]+)",
    "date": r"Invoice Date:\s*(\d{4}-\d{2}-\d{2})",
    "vendor": r"(?m)^([A-Z][A-Za-z0-9 &.,'-]+)\nTAX INVOICE",
    "customer": r"Bill To:\s*(.+)",
    "currency": r"Currency:\s*([A-Z]{3})",
    "subtotal": r"Subtotal:\s*([\d,]+\.\d{2})",
    "tax": r"Tax:\s*([\d,]+\.\d{2})",
    "total": r"Grand Total:\s*([\d,]+\.\d{2})",
}
def number(v):
    return float(v.replace(",", "")) if v else None
def extract(path):
    with pdfplumber.open(path) as pdf:
        txt = "\n".join(page.extract_text() or "" for page in pdf.pages)
    row = {"source_file": path.name}
    for field, pattern in PATTERNS.items():
        m = re.search(pattern, txt)
        value = m.group(1).strip() if m else None
        row[field] = number(value) if field in {"subtotal", "tax", "total"} else value
    row["status"] = "OK" if row["invoice_no"] and row["total"] is not None else "REVIEW"
    return row
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input_folder", type=Path)
    ap.add_argument("--output", type=Path, default=Path("invoice_register.xlsx"))
    args = ap.parse_args()
    rows = [extract(p) for p in sorted(args.input_folder.glob("*.pdf"))]
    wb = Workbook()
    ws = wb.active
    ws.title = "Invoice Register"
    headers = ["source_file", "invoice_no", "date", "vendor", "customer", "currency", "subtotal", "tax", "total", "status"]
    ws.append(headers)
    for r in rows:
        ws.append([r.get(h) for h in headers])
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="253858")
        c.alignment = Alignment(horizontal="center")
    for col in ws.columns:
        ws.column_dimensions[get_column_letter(col[0].column)].width = min(max(max(len(str(c.value or "")) for c in col) + 2, 12), 34)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            if c.column in (7, 8, 9) and c.value is not None:
                c.number_format = '#,##0.00'
    sm = wb.create_sheet("Summary")
    sm.append(["Metric", "Value"])
    sm.append(["Invoices processed", len(rows)])
    sm.append(["Total invoice value", sum((r["total"] or 0) for r in rows)])
    sm.append(["Invoices needing review", sum(r["status"] != "OK" for r in rows)])
    for c in sm[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="253858")
    sm.column_dimensions["A"].width = 28
    sm.column_dimensions["B"].width = 20
    sm["B3"].number_format = '#,##0.00'
    args.output.parent.mkdir(parents=True, exist_ok=True)
    wb.save(args.output)
    print(f"Processed {len(rows)} PDFs -> {args.output}")
if __name__ == "__main__":
    main()
