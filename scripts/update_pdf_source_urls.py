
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
    "pdf_dataset_inventory_before_source_urls_"
    + datetime.now().strftime("%Y%m%d_%H%M%S")
    + ".csv"
)

# Official source records identified for these documents.
# PDF-004 is intentionally excluded because its official
# issuing entity and source have not yet been established.

source_updates = {
    "PDF-001": {
        "url": (
            "https://www.rbi.org.in/"
            "Scripts/AnnualReportMainDisplay.aspx"
        ),
        "note": (
            "Official RBI Annual Report page identified for "
            "the 2025-26 report. Local PDF identity still "
            "requires comparison with the official download."
        )
    },
    "PDF-002": {
        "url": (
            "https://www.rbi.org.in/"
            "Scripts/AnnualReportPublications.aspx?Id=1432"
        ),
        "note": (
            "Official RBI Annual Report 2024-25, Chapter II: "
            "Economic Review. Local PDF identity still "
            "requires comparison with the official chapter."
        )
    },
    "PDF-003": {
        "url": (
            "https://www.rbi.org.in/"
            "Scripts/PublicationReportDetails.aspx?ID=1154"
        ),
        "note": (
            "Official RBI record for National Strategy for "
            "Financial Inclusion 2019-2024."
        )
    },
    "PDF-005": {
        "url": (
            "https://www.rbi.org.in/"
            "Scripts/PublicationsView.aspx?id=24085"
        ),
        "note": (
            "Official RBI Monetary Policy Report, October 2026."
        )
    },
    "PDF-006": {
        "url": (
            "https://www.rbi.org.in/"
            "Scripts/PublicationReportDetails.aspx?ID=1156"
        ),
        "note": (
            "Official RBI record for National Strategy for "
            "Financial Education 2020-2025."
        )
    },
    "PDF-007": {
        "url": (
            "https://nsearchives.nseindia.com/web/mediaattachment/"
            "2026-03/Q3FY26_Corporate_Earnings_Review_"
            "20260305120652.pdf"
        ),
        "note": (
            "Exact filename match found in the official NSE "
            "archives. Local PDF identity should still be "
            "checked against the archived file."
        )
    },
    "PDF-008": {
        "url": (
            "https://www.rbi.org.in/"
            "Scripts/BS_ViewBulletin.aspx?Id=24587"
        ),
        "note": (
            "Official RBI Bulletin November 2026 article: "
            "State of the Economy."
        )
    },
    "PDF-009": {
        "url": (
            "https://www.rbi.org.in/"
            "Scripts/BS_ViewBulletin.aspx?Id=21604"
        ),
        "note": (
            "Official RBI Bulletin February 2023 article: "
            "The Long Shadow of Federal Reserve's Actions: "
            "Monetary Policy and Uncertainty Spillovers to India. "
            "Local filename differs from the actual article title."
        )
    },
    "PDF-010": {
        "url": (
            "https://www.rbi.org.in/"
            "scripts/bs_viewbulletin.aspx/"
            "scripts/BS_ViewBulletin.aspx?Id=24589"
        ),
        "note": (
            "Official RBI Bulletin November 2026 article: "
            "Performance of the NBFC Sector during 2025-26: "
            "A Review."
        )
    },
    "PDF-011": {
        "url": (
            "https://www.rbi.org.in/"
            "Scripts/BS_ViewBulletin.aspx?Id=24588"
        ),
        "note": (
            "Official RBI Bulletin November 2026 article: "
            "Shifting Drivers of Imported Inflation."
        )
    }
}

# Create backup before changing the inventory.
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

    if document_id in source_updates:
        update = source_updates[document_id]

        row["source_url"] = update["url"]

        existing_note = row.get("review_notes", "").strip()
        source_note = update["note"]

        if source_note not in existing_note:
            row["review_notes"] = (
                existing_note + " " + source_note
            ).strip()

        found.add(document_id)

with INVENTORY.open(
    "w", encoding="utf-8-sig", newline=""
) as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("PDF SOURCE URL UPDATE")
print("=====================")
print(f"Total inventory records: {len(rows)}")
print(f"Source URLs updated: {len(found)}")

for document_id in sorted(found):
    print(f"{document_id}: SOURCE URL ADDED")

missing = set(source_updates) - found

if missing:
    print(f"WARNING - IDs not found: {sorted(missing)}")

print("\nPDF-004: SOURCE VERIFICATION STILL PENDING")
print("Source authenticity statuses were NOT changed.")
print("Ingestion statuses were NOT changed.")
print(f"Backup: {BACKUP}")
print(f"Updated inventory: {INVENTORY}")
