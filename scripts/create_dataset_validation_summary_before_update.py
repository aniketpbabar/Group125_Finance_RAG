
from pathlib import Path
import csv

PROJECT = Path(__file__).resolve().parents[1]
META = PROJECT / "dataset" / "metadata"

def read_csv(filename):
    path = META / filename

    if not path.exists():
        print(f"WARNING: Missing {filename}")
        return []

    with path.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        return list(csv.DictReader(file))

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
    row["text_coverage_status"] == "TEXT AVAILABLE ON ALL PAGES"
    for row in coverage
)

partial_text = sum(
    row["text_coverage_status"] == "PARTIAL TEXT - REVIEW REQUIRED"
    for row in coverage
)

unknown_pages = sum(
    row.get("review_notes", "").strip().upper() == "UNKNOWN"
    for row in problem_pages
)

report = []

report.append("GROUP 125 - FINANCE RAG DATASET VALIDATION")
report.append("=" * 48)
report.append("")
report.append("PDF INVENTORY")
report.append(f"Total PDF files: {len(inventory)}")
report.append(f"Total PDF pages: {total_pages}")
report.append("")
report.append("TEXT EXTRACTION")
report.append(f"PDFs with full text coverage: {full_text}")
report.append(f"PDFs with partial text coverage: {partial_text}")
report.append("")
report.append("PROBLEM PAGE REVIEW")
report.append(f"Pages identified: {len(problem_pages)}")
report.append(f"Pages marked UNKNOWN: {unknown_pages}")
report.append("Visual verification: PENDING")
report.append("")
report.append("IMAGE OCR")
report.append(f"Image records: {len(ocr_report)}")
report.append("OCR accuracy verification: PENDING")
report.append("")
report.append("SOURCE AUTHENTICITY")
report.append("Publisher/source verification: PENDING")
report.append("")
report.append("INGESTION DECISION")
report.append("Dataset approval: NOT YET APPROVED")
report.append("")

output_file = META / "dataset_validation_summary.txt"
output_file.write_text("\n".join(report), encoding="utf-8")

print("\n".join(report))
print(f"\nSummary saved: {output_file}")
