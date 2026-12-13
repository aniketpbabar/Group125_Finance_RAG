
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
        print(f"WARNING: Folder not found: {folder}")
        continue

    for pdf_file in sorted(folder.glob("*.pdf")):
        try:
            reader = PdfReader(str(pdf_file))
            total_pages = len(reader.pages)
            pages_with_text = 0
            pages_without_text = []
            total_characters = 0

            for page_number, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                character_count = len(text.strip())

                total_characters += character_count

                if character_count >= 20:
                    pages_with_text += 1
                else:
                    pages_without_text.append(page_number)

            pages_without_count = total_pages - pages_with_text

            if total_pages == 0:
                status = "EMPTY PDF"
            elif pages_with_text == total_pages:
                status = "TEXT AVAILABLE ON ALL PAGES"
            elif pages_with_text == 0:
                status = "POSSIBLY SCANNED - OCR REVIEW"
            else:
                status = "PARTIAL TEXT - REVIEW REQUIRED"

            rows.append({
                "filename": pdf_file.name,
                "total_pages": total_pages,
                "pages_with_text": pages_with_text,
                "pages_without_text": pages_without_count,
                "total_extracted_characters": total_characters,
                "pages_without_text_numbers": ", ".join(
                    map(str, pages_without_text)
                ),
                "text_coverage_status": status,
                "ocr_required": (
                    "YES - CHECK PDF"
                    if pages_without_count > 0
                    else "NO - BASIC EXTRACTION AVAILABLE"
                ),
            })

            print(
                f"{pdf_file.name} | "
                f"{pages_with_text}/{total_pages} pages with text | "
                f"{status}"
            )

        except Exception as error:
            rows.append({
                "filename": pdf_file.name,
                "total_pages": "",
                "pages_with_text": "",
                "pages_without_text": "",
                "total_extracted_characters": "",
                "pages_without_text_numbers": "",
                "text_coverage_status": "READ ERROR",
                "ocr_required": f"REVIEW ERROR: {error}",
            })

            print(f"{pdf_file.name} | READ ERROR: {error}")

output_file = OUTPUT_DIR / "pdf_text_coverage_report.csv"

fieldnames = [
    "filename",
    "total_pages",
    "pages_with_text",
    "pages_without_text",
    "total_extracted_characters",
    "pages_without_text_numbers",
    "text_coverage_status",
    "ocr_required",
]

with output_file.open(
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("\nPDF TEXT COVERAGE CHECK COMPLETED")
print("=================================")
print(f"PDF files checked: {len(rows)}")
print(f"Report: {output_file}")
