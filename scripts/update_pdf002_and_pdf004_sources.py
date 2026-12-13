
from pathlib import Path
import csv
import shutil
from datetime import datetime

PROJECT = Path(__file__).resolve().parents[1]
METADATA = PROJECT / "dataset" / "metadata"

INVENTORY = METADATA / "pdf_dataset_inventory.csv"
REPORT = METADATA / "pdf_source_verification_report.csv"

PDF002_URL = (
    "https://rbidocs.rbi.org.in/rdocs/AnnualReport/PDFs/"
    "02ECONOMIC290526A740C58028714AF48C37BEFC380C3BBE.PDF"
)

PDF004_URL = (
    "https://www.nseindia.in/static/"
    "investor-relations/annual-reports"
)

def update_csv(path, updates, backup_prefix):
    backup = path.with_name(
        backup_prefix
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".csv"
    )

    shutil.copy2(path, backup)

    with path.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        reader = csv.DictReader(file)
        fields = reader.fieldnames
        rows = list(reader)

    found = set()

    for row in rows:
        doc_id = row["document_id"]

        if doc_id in updates:
            for key, value in updates[doc_id].items():
                row[key] = value
            found.add(doc_id)

    with path.open(
        "w", encoding="utf-8-sig", newline=""
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    return found, backup


inventory_updates = {
    "PDF-002": {
        "source_url": PDF002_URL,
        "review_notes": (
            "Direct RBI PDF URL recorded for Annual Report "
            "2024-25, Chapter II: Economic Review."
        )
    },
    "PDF-004": {
        "pdf_title": (
            "Integrated Annual Report 2025-26 - "
            "National Stock Exchange of India Limited"
        ),
        "source_url": PDF004_URL,
        "review_notes": (
            "Cover and first inside page identify National Stock "
            "Exchange of India Limited. Official NSE annual "
            "reports page identified. Exact local-file comparison "
            "is still pending."
        )
    }
}

report_updates = {
    "PDF-002": {
        "source_url": PDF002_URL,
        "publisher": "Reserve Bank of India",
        "source_status": "OFFICIAL DIRECT PDF URL IDENTIFIED",
        "identity_status": "TITLE MATCHED",
        "local_file_comparison": "NOT COMPARED",
        "authenticity_decision": "PENDING",
        "notes": (
            "Direct RBI PDF URL supplied and recorded. "
            "Local file comparison still pending."
        )
    },
    "PDF-004": {
        "pdf_title": (
            "Integrated Annual Report 2025-26 - "
            "National Stock Exchange of India Limited"
        ),
        "publisher": "National Stock Exchange of India Limited",
        "source_url": PDF004_URL,
        "source_status": "OFFICIAL NSE ANNUAL REPORT PAGE IDENTIFIED",
        "identity_status": (
            "TITLE, ISSUER AND PERIOD MATCHED"
        ),
        "local_file_comparison": "NOT COMPARED",
        "authenticity_decision": "PENDING",
        "notes": (
            "Cover and first inside page identify National Stock "
            "Exchange of India Limited. NSE official annual "
            "reports page lists the 34th Annual Report for 2026. "
            "Exact local-file comparison remains pending."
        )
    }
}

inventory_found, inventory_backup = update_csv(
    INVENTORY,
    inventory_updates,
    "pdf_inventory_before_pdf002_pdf004_update_"
)

report_found, report_backup = update_csv(
    REPORT,
    report_updates,
    "pdf_verification_before_pdf002_pdf004_update_"
)

print("PDF-002 AND PDF-004 UPDATE")
print("=========================")
print("Inventory records updated:", sorted(inventory_found))
print("Verification records updated:", sorted(report_found))

print("\nPDF-002: Direct RBI PDF URL recorded.")
print("PDF-004: NSE publisher and official annual report page recorded.")

print("\nAuthenticity statuses remain pending.")
print("Ingestion statuses remain unchanged.")
print("Local file comparisons remain pending.")

print("\nInventory backup:", inventory_backup)
print("Verification backup:", report_backup)
