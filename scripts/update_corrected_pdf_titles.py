
from pathlib import Path
import csv
import shutil
from datetime import datetime

PROJECT = Path(__file__).resolve().parents[1]

INVENTORY = (
    PROJECT / "dataset" / "metadata"
    / "pdf_dataset_inventory.csv"
)

# Keep a backup before modifying the inventory.
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
BACKUP = INVENTORY.with_name(
    f"pdf_dataset_inventory_backup_{timestamp}.csv"
)

shutil.copy2(INVENTORY, BACKUP)

corrected_documents = {
    "PDF-001": {
        "title": (
            "Report of the Central Board of Directors on "
            "the working of the Reserve Bank of India for "
            "the year ended March 31, 2026"
        ),
        "note": (
            "Document title identified from user inspection. "
            "RBI publisher identity to be verified against "
            "official source."
        )
    },
    "PDF-003": {
        "title": "National Strategy for Financial Inclusion (NSFI)",
        "note": (
            "Document identified by user as NSFI. "
            "Strategy period and issuing institution "
            "still require verification."
        )
    },
    "PDF-004": {
        "title": "Integrated Annual Report 2025-26 (Nifty 50)",
        "note": (
            "User identifies this document as Nifty 50. "
            "Exact issuing entity and official source "
            "still require verification."
        )
    },
    "PDF-006": {
        "title": "National Strategy for Financial Education (NSFE) 2020-2025",
        "note": (
            "Title supported by embedded PDF metadata "
            "and user inspection. Official source "
            "verification still pending."
        )
    }
}

with INVENTORY.open(
    "r", encoding="utf-8-sig", newline=""
) as file:
    reader = csv.DictReader(file)
    fieldnames = reader.fieldnames
    rows = list(reader)

updated = []

for row in rows:
    document_id = row["document_id"]

    if document_id in corrected_documents:
        details = corrected_documents[document_id]

        row["pdf_title"] = details["title"]
        row["review_notes"] = details["note"]

        updated.append(document_id)

with INVENTORY.open(
    "w", encoding="utf-8-sig", newline=""
) as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("CORRECTED PDF TITLE UPDATE")
print("==========================")
print(f"Total inventory records: {len(rows)}")
print(f"Records updated: {len(updated)}")

for document_id in updated:
    print(f"{document_id}: {corrected_documents[document_id]['title']}")

print("\nFields updated: pdf_title, review_notes")
print("Source URLs: Not modified")
print("Authenticity statuses: Not modified")
print(f"Backup created: {BACKUP}")
print(f"Updated inventory: {INVENTORY}")

if len(updated) != len(corrected_documents):
    print("\nWARNING: Some expected document IDs were not found.")
