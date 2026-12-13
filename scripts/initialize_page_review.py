
from pathlib import Path
import csv

PROJECT = Path(__file__).resolve().parents[1]

REPORT = (
    PROJECT
    / "dataset"
    / "metadata"
    / "pdf_problem_pages_review.csv"
)

with REPORT.open(
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:
    rows = list(csv.DictReader(file))
    fieldnames = list(rows[0].keys()) if rows else []

updated = 0

for row in rows:
    if not row.get("review_notes", "").strip():
        row["review_notes"] = "UNKNOWN"
        updated += 1

with REPORT.open(
    "w",
    encoding="utf-8-sig",
    newline=""
) as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("PAGE REVIEW INITIALIZATION")
print("==========================")
print(f"Total pages: {len(rows)}")
print(f"Marked UNKNOWN: {updated}")
print("Visual verification: STILL PENDING")
print(f"Updated file: {REPORT}")
