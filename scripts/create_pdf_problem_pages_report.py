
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

METADATA_DIR = PROJECT / "dataset" / "metadata"

COVERAGE_FILE = METADATA_DIR / "pdf_text_coverage_report.csv"
OUTPUT_FILE = METADATA_DIR / "pdf_problem_pages_review.csv"

# Read the existing coverage report.
with COVERAGE_FILE.open(
    "r", encoding="utf-8-sig", newline=""
) as file:
    coverage_rows = list(csv.DictReader(file))

pdf_lookup = {}

for folder in PDF_FOLDERS:
    if folder.exists():
        for pdf_file in folder.glob("*.pdf"):
            pdf_lookup[pdf_file.name] = pdf_file

review_rows = []

for row in coverage_rows:
    filename = row["filename"]
    page_numbers = row["pages_without_text_numbers"].strip()

    if not page_numbers:
        continue

    pdf_file = pdf_lookup.get(filename)

    if pdf_file is None:
        print(f"PDF NOT FOUND: {filename}")
        continue

    try:
        reader = PdfReader(str(pdf_file))

        for page_text in page_numbers.split(","):
            page_number = int(page_text.strip())

            # Convert one-based page number to zero-based index.
            page = reader.pages[page_number - 1]
            extracted_text = page.extract_text() or ""

            review_rows.append({
                "filename": filename,
                "page_number": page_number,
                "extracted_characters": len(extracted_text.strip()),
                "extracted_text_preview": extracted_text[:1500],
                "review_status": "MANUAL PAGE INSPECTION REQUIRED",
                "review_notes": "",
            })

    except Exception as error:
        print(f"ERROR: {filename}: {error}")

METADATA_DIR.mkdir(parents=True, exist_ok=True)

fieldnames = [
    "filename",
    "page_number",
    "extracted_characters",
    "extracted_text_preview",
    "review_status",
    "review_notes",
]

with OUTPUT_FILE.open(
    "w", encoding="utf-8-sig", newline=""
) as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(review_rows)

print("\nPDF PROBLEM-PAGE REPORT COMPLETED")
print("=================================")
print(f"Pages listed for review: {len(review_rows)}")
print(f"Output: {OUTPUT_FILE}")

