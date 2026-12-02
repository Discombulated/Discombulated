"""Generate three synthetic text-based invoice PDFs for the demo."""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

DATA = [
("Northstar Office Supplies","INV-2026-104","2026-11-18","Acme Studio",[("A4 Paper Ream",10,350),("Printer Toner",2,4500)],12500,2250,14750),
("Brightline IT Services","INV-2026-105","2026-11-20","Acme Studio",[("Monthly Support",1,12000),("Network Setup",1,6000)],18000,3240,21240),
("Metro Packaging Co.","INV-2026-106","2026-11-22","Acme Studio",[("Corrugated Boxes",200,28),("Packing Tape",20,100)],7600,1368,8968),
]
out=Path("sample_invoices"); out.mkdir(exist_ok=True)
for i,(vendor,no,date,customer,items,sub,tax,total) in enumerate(DATA,1):
    p=out/f"invoice_{i}.pdf"; c=canvas.Canvas(str(p),pagesize=A4); y=790
    c.setFont("Helvetica-Bold",18); c.drawString(50,y,vendor); y-=35
    c.setFont("Helvetica-Bold",13); c.drawString(50,y,"TAX INVOICE"); y-=28
    c.setFont("Helvetica",10)
    for line in [f"Invoice Number: {no}",f"Invoice Date: {date}",f"Bill To: {customer}","Currency: INR"]:
        c.drawString(50,y,line); y-=18
    y-=10; c.setFont("Helvetica-Bold",10)
    c.drawString(50,y,"Description"); c.drawString(300,y,"Qty"); c.drawString(360,y,"Unit Price"); c.drawString(465,y,"Line Total")
    y-=8; c.line(50,y,545,y); y-=20; c.setFont("Helvetica",10)
    for desc,qty,price in items:
        c.drawString(50,y,desc); c.drawRightString(330,y,str(qty))
        c.drawRightString(425,y,f"{price:,.2f}"); c.drawRightString(545,y,f"{qty*price:,.2f}"); y-=20
    y-=12; c.drawRightString(545,y,f"Subtotal: {sub:,.2f}"); y-=18
    c.drawRightString(545,y,f"Tax: {tax:,.2f}"); y-=18
    c.setFont("Helvetica-Bold",11); c.drawRightString(545,y,f"Grand Total: {total:,.2f}")
    c.save()
print(f"Generated {len(DATA)} synthetic invoices in {out}/")
