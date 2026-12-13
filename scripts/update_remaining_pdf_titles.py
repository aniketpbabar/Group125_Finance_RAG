
from pathlib import Path
import csv
import shutil
from datetime import datetime

PROJECT = Path(__file__).resolve().parents[1]
INVENTORY = (
    PROJECT / "dataset" / "metadata"
    / "pdf_dataset_inventory.csv"
)

BACKUP = INVENTORY.with_name(
    "pdf_dataset_inventory_before_remaining_titles_"
    + datetime.now().strftime("%Y%m%d_%H%M%S")
    + ".csv"
)

updates = {
    "PDF-002": {
        "title": "Annual Report 2024-25 - Chapter II: Economic Review",
        "note": (
            "First-page text matches RBI Annual Report 2024-25, "
            "Chapter II: Economic Review. Official RBI record "
            "identified; local file identity should be checked "
            "against the official document."
        )
    },
    "PDF-003": {
        "title": "National Strategy for Financial Inclusion (NSFI) 2019-2024",
        "note": (
            "Title and period match the official RBI/SEBI-hosted "
            "NSFI 2019-2024 document."
        )
    },
    "PDF-005": {
        "title": "Monetary Policy Report - October 2026",
        "note": (
            "First page identifies October 2026. Matching official "
            "RBI Monetary Policy Report record found."
        )
    },
    "PDF-007": {
        "title": "Q3FY26 Earnings Review: A Broad-Based Recovery",
        "note": (
            "First-page text and filename match NSE Corporate "
            "Performance Review, March 2026, Volume 7, Issue 3."
        )
    },
    "PDF-008": {
        "title": "State of the Economy",
        "note": (
            "First-page text matches RBI Bulletin November 2026 "
            "article. Official RBI record identified."
        )
    },
    "PDF-009": {
        "title": (
            "The Long Shadow of Federal Reserve's Actions: "
            "Monetary Policy and Uncertainty Spillovers to India"
        ),
        "note": (
            "First-page text matches RBI Bulletin February 2023. "
            "Local filename does not match the actual article title. "
            "Do not confuse with the separate November 2026 article."
        )
    },
    "PDF-010": {
        "title": (
            "Performance of the NBFC Sector during 2025-26: A Review"
        ),
        "note": (
            "First-page text matches RBI Bulletin November 2026 "
            "article. Official RBI record identified."
        )
    },
    "PDF-011": {
        "title": (
            "Shifting Drivers of Imported Inflation: COVID-19 "
            "Pandemic to the West Asia Conflict"
        ),
        "note": (
            "First-page text matches RBI Bulletin November 2026 "
            "article. Official RBI record identified."
        )
    }
}

shutil.copy2(INVENTORY, BACKUP)

with INVENTORY.open(
    "r", encoding="utf-8-sig", newline=""
) as file:
    reader = csv.DictReader(file)
    fields = reader.fieldnames
    rows = list(reader)

found = set()

for row in rows:
    document_id = row["document_id"]

    if document_id in updates:
        row["pdf_title"] = updates[document_id]["title"]
        row["review_notes"] = updates[document_id]["note"]
        found.add(document_id)

with INVENTORY.open(
    "w", encoding="utf-8-sig", newline=""
) as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("REMAINING PDF TITLE UPDATE")
print("===========================")
print(f"Total inventory records: {len(rows)}")
print(f"Records updated: {len(found)}")

for document_id in sorted(found):
    print(f"{document_id}: {updates[document_id]['title']}")

missing = set(updates) - found
if missing:
    print(f"WARNING - IDs not found: {sorted(missing)}")

print("\nOnly pdf_title and review_notes were changed.")
print("Source URLs and authenticity statuses were not changed.")
print(f"Backup: {BACKUP}")
print(f"Updated inventory: {INVENTORY}")
