
from pathlib import Path
import csv
import fitz
import pymupdf

PROJECT = Path(__file__).resolve().parents[1]

PDF_FOLDERS = [
    PROJECT / "dataset" / "long_pdfs",
    PROJECT / "dataset" / "short_pdfs",
]

METADATA_DIR = PROJECT / "dataset" / "metadata"

CSV_FILE = METADATA_DIR / "pdf_problem_pages_review.csv"
OUTPUT_FILE = METADATA_DIR / "pdf_problem_pages_visual_review.pdf"

pdf_lookup = {}

for folder in PDF_FOLDERS:
    if folder.exists():
        for pdf_file in folder.glob("*.pdf"):
            pdf_lookup[pdf_file.name] = pdf_file

with CSV_FILE.open(
    "r", encoding="utf-8-sig", newline=""
) as file:
    rows = list(csv.DictReader(file))

output = pymupdf.open()
missing_files = []

for row in rows:
    filename = row["filename"]
    page_number = int(row["page_number"])

    pdf_path = pdf_lookup.get(filename)

    if pdf_path is None:
        missing_files.append(filename)
        continue

    source = fitz.open(pdf_path)

    if page_number < 1 or page_number > len(source):
        print(f"INVALID PAGE: {filename} | {page_number}")
        source.close()
        continue

    # Insert the original PDF page into the review document.
    output.insert_pdf(
        source,
        from_page=page_number - 1,
        to_page=page_number - 1
    )

    source.close()

    print(f"Added: {filename} | Page {page_number}")

output.save(OUTPUT_FILE)
output.close()

print("\nVISUAL REVIEW PDF CREATED")
print("==========================")
print(f"Pages requested: {len(rows)}")
print(f"Missing PDF files: {len(missing_files)}")
print(f"Output: {OUTPUT_FILE}")

for filename in missing_files:
    print("MISSING:", filename)
