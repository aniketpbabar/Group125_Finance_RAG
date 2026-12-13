
from pathlib import Path
import csv

try:
    from pypdf import PdfReader
except ImportError:
    from PyPDF2 import PdfReader

PROJECT = Path(__file__).resolve().parents[1]

PDF_FOLDERS = [
    PROJECT / "dataset" / "long_pdfs",
    PROJECT / "dataset" / "short_pdfs",
]

OUTPUT_DIR = PROJECT / "dataset" / "metadata"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

rows = []

for folder in PDF_FOLDERS:
    if not folder.exists():
        print(f"Folder not found: {folder}")
        continue

    for pdf_file in sorted(folder.glob("*.pdf")):
        try:
            reader = PdfReader(str(pdf_file))

            if len(reader.pages) == 0:
                first_page_text = ""
                status = "EMPTY PDF"
            else:
                first_page_text = (
                    reader.pages[0].extract_text() or ""
                )
                status = (
                    "TEXT EXTRACTED"
                    if first_page_text.strip()
                    else "NO TEXT - MANUAL REVIEW"
                )

            rows.append({
                "filename": pdf_file.name,
                "page_count": len(reader.pages),
                "review_status": status,
                "first_page_preview": first_page_text[:2000],
            })

            print(f"{pdf_file.name} | {status}")

        except Exception as error:
            rows.append({
                "filename": pdf_file.name,
                "page_count": "",
                "review_status": "READ ERROR",
                "first_page_preview": str(error),
            })

output_file = OUTPUT_DIR / "pdf_first_page_review.csv"

with output_file.open(
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "filename",
            "page_count",
            "review_status",
            "first_page_preview",
        ],
    )
    writer.writeheader()
    writer.writerows(rows)

print("\nPDF FIRST-PAGE REVIEW COMPLETED")
print(f"PDF files reviewed: {len(rows)}")
print(f"Report: {output_file}")
