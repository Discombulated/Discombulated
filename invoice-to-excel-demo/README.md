# Invoice-to-Excel Automation Demo

A small Python demo that extracts invoice number, date, vendor, customer, currency, subtotal, tax and total from text-based PDF invoices into an Excel workbook.

## Quick start
```bash
python -m pip install -r requirements.txt
python generate_samples.py
python invoice_to_excel.py sample_invoices --output output/invoice_register.xlsx
```

## Included
- `generate_samples.py`: creates three synthetic PDF invoices for testing.
- `invoice_to_excel.py`: extracts common invoice fields using pdfplumber and writes an Excel register plus summary.
- `requirements.txt`: dependencies.

## Output
The workbook contains an invoice register with filters and a summary sheet showing invoice count, total invoice value and invoices needing review.

## Limitations
This version handles text-based PDFs with a consistent layout. Scanned/image-only invoices need OCR. Real supplier templates may require pattern adjustments. Missing invoice numbers or totals are marked REVIEW. All sample data is synthetic.

## Demo validation
The companion local demo was run against three synthetic invoices. It extracted all three records and produced a total invoice value of INR 44,958. This is a controlled sample test, not a claim of client deployment.
