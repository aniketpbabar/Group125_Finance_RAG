
from pathlib import Path
import csv

PROJECT = Path(__file__).resolve().parents[1]

METADATA = PROJECT / "dataset" / "metadata"

INVENTORY = METADATA / "pdf_dataset_inventory.csv"

OUTPUT = METADATA / "pdf_source_verification_report.csv"

# These are evidence notes, not final authenticity approvals.
evidence = {
    "PDF-001": {
        "publisher": "Reserve Bank of India",
        "source_status": "OFFICIAL SOURCE PAGE IDENTIFIED",
        "identity_status": "TITLE IDENTIFIED; FILE COMPARISON PENDING",
        "file_status": "NOT COMPARED",
        "notes": "RBI annual report archive URL recorded. Confirm exact report edition and local file identity."
    },
    "PDF-002": {
        "publisher": "Reserve Bank of India",
        "source_status": "OFFICIAL SOURCE IDENTIFIED",
        "identity_status": "TITLE MATCHED",
        "file_status": "NOT COMPARED",
        "notes": "Annual Report 2024-25, Chapter II: Economic Review. Local first-page text matches the official RBI chapter."
    },
    "PDF-003": {
        "publisher": "Reserve Bank of India",
        "source_status": "OFFICIAL SOURCE IDENTIFIED",
        "identity_status": "TITLE AND PERIOD MATCHED",
        "file_status": "NOT COMPARED",
        "notes": "National Strategy for Financial Inclusion 2019-2024."
    },
    "PDF-004": {
        "publisher": "NOT ESTABLISHED",
        "source_status": "PENDING",
        "identity_status": "ISSUER AND SOURCE NOT CONFIRMED",
        "file_status": "NOT COMPARED",
        "notes": "Integrated Annual Report 2025-26. Identify the issuing organisation from the cover before assigning a source."
    },
    "PDF-005": {
        "publisher": "Reserve Bank of India",
        "source_status": "OFFICIAL SOURCE IDENTIFIED",
        "identity_status": "TITLE AND PERIOD MATCHED",
        "file_status": "NOT COMPARED",
        "notes": "Monetary Policy Report - October 2026. Parser warnings require additional file-integrity inspection."
    },
    "PDF-006": {
        "publisher": "Reserve Bank of India",
        "source_status": "OFFICIAL SOURCE IDENTIFIED",
        "identity_status": "TITLE AND PERIOD MATCHED",
        "file_status": "NOT COMPARED",
        "notes": "National Strategy for Financial Education 2020-2025."
    },
    "PDF-007": {
        "publisher": "National Stock Exchange of India",
        "source_status": "OFFICIAL SOURCE IDENTIFIED",
        "identity_status": "TITLE AND DOCUMENT DETAILS MATCHED",
        "file_status": "NOT COMPARED",
        "notes": "NSE Corporate Performance Review, March 2026, Volume 7, Issue 3."
    },
    "PDF-008": {
        "publisher": "Reserve Bank of India",
        "source_status": "OFFICIAL SOURCE IDENTIFIED",
        "identity_status": "TITLE MATCHED",
        "file_status": "NOT COMPARED",
        "notes": "State of the Economy, RBI Bulletin November 2026."
    },
    "PDF-009": {
        "publisher": "Reserve Bank of India",
        "source_status": "OFFICIAL SOURCE IDENTIFIED",
        "identity_status": "ACTUAL TITLE IDENTIFIED",
        "file_status": "NOT COMPARED",
        "notes": "RBI Bulletin February 2023. Original local filename is misleading; actual article title is recorded in the inventory."
    },
    "PDF-010": {
        "publisher": "Reserve Bank of India",
        "source_status": "OFFICIAL SOURCE IDENTIFIED",
        "identity_status": "TITLE MATCHED",
        "file_status": "NOT COMPARED",
        "notes": "Performance of the NBFC Sector during 2025-26: A Review. Corrected official RBI URL."
    },
    "PDF-011": {
        "publisher": "Reserve Bank of India",
        "source_status": "OFFICIAL SOURCE IDENTIFIED",
        "identity_status": "TITLE MATCHED",
        "file_status": "NOT COMPARED",
        "notes": "Shifting Drivers of Imported Inflation, RBI Bulletin November 2026."
    }
}

with INVENTORY.open(
    "r", encoding="utf-8-sig", newline=""
) as file:
    reader = csv.DictReader(file)
    inventory_rows = list(reader)

fields = [
    "document_id",
    "filename",
    "pdf_title",
    "publisher",
    "source_url",
    "source_status",
    "identity_status",
    "local_file_comparison",
    "authenticity_decision",
    "notes"
]

report_rows = []

for item in inventory_rows:
    doc_id = item["document_id"]
    record = evidence.get(doc_id, {})

    report_rows.append({
        "document_id": doc_id,
        "filename": item["filename"],
        "pdf_title": item["pdf_title"],
        "publisher": record.get("publisher", "PENDING"),
        "source_url": item["source_url"],
        "source_status": record.get("source_status", "PENDING"),
        "identity_status": record.get("identity_status", "PENDING"),
        "local_file_comparison": record.get(
            "file_status", "NOT COMPARED"
        ),
        "authenticity_decision": "PENDING",
        "notes": record.get("notes", "")
    })

with OUTPUT.open(
    "w", encoding="utf-8-sig", newline=""
) as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(report_rows)

print("PDF SOURCE VERIFICATION REPORT")
print("==============================")
print("Total PDFs:", len(report_rows))
print(
    "Official source URLs recorded:",
    sum(bool(row["source_url"]) for row in report_rows)
)
print(
    "Source verification pending:",
    sum(row["source_status"] == "PENDING" for row in report_rows)
)
print("Local file comparisons completed: 0")
print("Final authenticity decisions: 0")
print("\nOutput:", OUTPUT)
