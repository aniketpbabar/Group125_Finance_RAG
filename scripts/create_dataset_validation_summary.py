
from pathlib import Path
import csv
from collections import Counter

PROJECT = Path(__file__).resolve().parents[1]
META = PROJECT / "dataset" / "metadata"


def read_csv(filename):
    path = META / filename

    if not path.exists():
        print(f"WARNING: Missing {filename}")
        return []

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def count_status(rows, column, accepted):
    return sum(
        row.get(column, "").strip().upper() in accepted
        for row in rows
    )


inventory = read_csv("pdf_dataset_inventory.csv")
coverage = read_csv("pdf_text_coverage_report.csv")
problem_pages = read_csv("pdf_problem_pages_review.csv")
ocr_report = read_csv("ocr_verification_report.csv")

total_pages = sum(
    int(row["total_pages"])
    for row in coverage
    if row.get("total_pages", "").isdigit()
)

full_text = sum(
    row.get("text_coverage_status", "") ==
    "TEXT AVAILABLE ON ALL PAGES"
    for row in coverage
)

partial_text = sum(
    row.get("text_coverage_status", "") ==
    "PARTIAL TEXT - REVIEW REQUIRED"
    for row in coverage
)

# PDF visual classification
page_statuses = Counter(
    row.get("review_status", "").strip().upper()
    for row in problem_pages
)

classified_statuses = {
    "SCANNED_TEXT",
    "IMAGE_OR_CHART",
    "TABLE_OR_GRAPH",
    "INTENTIONALLY_BLANK",
    "UNREADABLE",
    "MISSING_OR_CORRUPT",
}

classified_pages = sum(
    count for status, count in page_statuses.items()
    if status in classified_statuses
)

pending_pages = len(problem_pages) - classified_pages

# OCR and image inspection
image_clear = sum(
    row.get("image_status", "").strip().upper()
    == "IMAGE VISUALLY CLEAR"
    for row in ocr_report
)

ocr_verified = sum(
    "VERIFIED" in row.get("content_accuracy", "").strip().upper()
    and "NOT YET VERIFIED" not in
    row.get("content_accuracy", "").strip().upper()
    for row in ocr_report
)

ocr_pending = len(ocr_report) - ocr_verified

# PDF authenticity comparison
authenticity = [
    row.get("source_authenticity", "").strip().upper()
    for row in inventory
]

byte_matches = sum(
    "SHA256 MATCH" in status and "DIFFERENT" not in status
    for status in authenticity
)

content_equivalence = sum(
    "CONTENT" in status and
    ("MATCH" in status or "EQUIVALENCE" in status)
    for status in authenticity
)

# Content review and ingestion status
content_completed = sum(
    "COMPLETED" in row.get("content_review", "").upper()
    for row in inventory
)

ingestion_approved = sum(
    "APPROVED" in row.get("ingestion_status", "").upper()
    and "NOT YET APPROVED" not in
    row.get("ingestion_status", "").upper()
    for row in inventory
)

# Build report
report = []

report.append("GROUP 125 - FINANCE RAG DATASET VALIDATION")
report.append("=" * 48)

report.append("\nPDF INVENTORY")
report.append(f"Total PDF files: {len(inventory)}")
report.append(f"Total PDF pages: {total_pages}")

report.append("\nTEXT EXTRACTION")
report.append(f"PDFs with full text coverage: {full_text}")
report.append(f"PDFs with partial text coverage: {partial_text}")

report.append("\nPDF AUTHENTICITY COMPARISON")
report.append(f"Byte-identical SHA-256 matches: {byte_matches}")
report.append(f"Content-equivalence records: {content_equivalence}")

report.append("\nPROBLEM PAGE VISUAL REVIEW")
report.append(f"Pages identified: {len(problem_pages)}")
report.append(f"Pages classified: {classified_pages}")
report.append(f"Pages pending classification: {pending_pages}")
report.append(
    f"Scanned-text pages: {page_statuses['SCANNED_TEXT']}"
)
report.append(
    f"Intentionally blank pages: {page_statuses['INTENTIONALLY_BLANK']}"
)

report.append("\nIMAGE OCR")
report.append(f"Image records: {len(ocr_report)}")
report.append(f"Images visually clear: {image_clear}")
report.append(f"OCR accuracy verified: {ocr_verified}")
report.append(f"OCR accuracy pending: {ocr_pending}")

report.append("\nTXT SOURCE MAPPING")
report.append("Four topic-based TXT notes: SOURCE MAPPING PENDING")
report.append("OCR TXT files: Accuracy verification pending")

report.append("\nCONTENT REVIEW")
report.append(f"PDF content reviews completed: {content_completed}")
report.append(f"PDF content reviews pending: {len(inventory) - content_completed}")

report.append("\nINGESTION DECISION")
report.append(f"PDFs approved for ingestion: {ingestion_approved}")
report.append(
    "Dataset approval: " +
    ("APPROVED" if ingestion_approved == len(inventory)
     else "NOT YET APPROVED")
)

report.append("\nIMPORTANT NOTES")
report.append(
    "Visual classification does not establish OCR accuracy."
)
report.append(
    "Content equivalence does not mean byte-identical files."
)
report.append(
    "Source mapping and content checks must be completed before ingestion."
)

output_file = META / "dataset_validation_summary.txt"
output_file.write_text("\n".join(report) + "\n", encoding="utf-8")

print("\n".join(report))
print(f"\nSummary saved: {output_file}")
