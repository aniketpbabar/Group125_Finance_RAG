
from pathlib import Path
import csv
from collections import Counter

PROJECT = Path(__file__).resolve().parents[1]

REPORT = (
    PROJECT
    / "dataset"
    / "metadata"
    / "pdf_problem_pages_review.csv"
)

ALLOWED = {
    "COVER_OR_TITLE_PAGE",
    "IMAGE_OR_CHART",
    "TABLE_OR_FINANCIAL_DATA",
    "SCANNED_TEXT",
    "BLANK_OR_DECORATIVE",
    "UNKNOWN",
}

with REPORT.open(
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:
    rows = list(csv.DictReader(file))

counts = Counter()
unclassified = []

for row in rows:
    note = row.get("review_notes", "").strip().upper()

    if note not in ALLOWED:
        unclassified.append(
            f'{row["filename"]} | Page {row["page_number"]}'
        )
    else:
        counts[note] += 1

print("\nPROBLEM PAGE CLASSIFICATION")
print("===========================")
print(f"Total pages: {len(rows)}")

for category in sorted(ALLOWED):
    print(f"{category}: {counts[category]}")

print(f"\nUnclassified pages: {len(unclassified)}")

for item in unclassified:
    print("PENDING:", item)

if not unclassified:
    print("\nAll pages have valid classifications.")
else:
    print("\nPlease complete the review_notes column.")
