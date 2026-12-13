
from pathlib import Path
import csv
import shutil
from datetime import datetime

PROJECT = Path(__file__).resolve().parents[1]
METADATA = PROJECT / "dataset" / "metadata"

INVENTORY = METADATA / "pdf_dataset_inventory.csv"
REPORT = METADATA / "pdf_source_verification_report.csv"

EXPECTED_HASH = (
    "8CF122F14DBD258391EECE77F50569BE95B372BF6AE171E6F65969AD1F67D185"
)

CORRECT_URL = (
    "https://www.rbi.org.in/Scripts/"
    "AnnualReportPublications.aspx?Id=1432"
)

def update_csv(path, updates, prefix):
    backup = path.with_name(
        prefix + datetime.now().strftime("%Y%m%d_%H%M%S") + ".csv"
    )
    shutil.copy2(path, backup)

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)

    found = False

    for row in rows:
        if row["document_id"] == "PDF-002":
            if path == INVENTORY:
                actual_hash = row["sha256"].strip().upper()
                if actual_hash != EXPECTED_HASH:
                    raise ValueError("Inventory SHA-256 mismatch.")

            for key, value in updates.items():
                row[key] = value

            found = True

    if not found:
        raise ValueError("PDF-002 not found: " + str(path))

    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    return backup

inventory_backup = update_csv(
    INVENTORY,
    {
        "source_url": CORRECT_URL,
        "source_authenticity": "VERIFIED - SHA256 MATCH WITH OFFICIAL RBI COPY",
        "review_notes": (
            "Local PDF SHA-256 exactly matches the official RBI "
            "2024-25 Chapter II Economic Review PDF. "
            "SHA-256: " + EXPECTED_HASH
        )
    },
    "inventory_before_pdf002_verification_"
)

report_backup = update_csv(
    REPORT,
    {
        "source_url": CORRECT_URL,
        "publisher": "Reserve Bank of India",
        "source_status": "OFFICIAL RBI SOURCE IDENTIFIED",
        "identity_status": "TITLE AND EDITION MATCHED",
        "local_file_comparison": "SHA256 MATCH",
        "authenticity_decision": "VERIFIED",
        "notes": (
            "Local PDF is byte-for-byte identical to the official "
            "RBI 2024-25 Economic Review PDF. "
            "SHA-256: " + EXPECTED_HASH
        )
    },
    "verification_before_pdf002_verification_"
)

print("PDF-002 VERIFICATION FINALIZED")
print("==============================")
print("SHA-256 comparison: MATCH")
print("Authenticity: VERIFIED")
print("Content review: PENDING")
print("Ingestion: NOT YET APPROVED")
print("Inventory backup:", inventory_backup)
print("Report backup:", report_backup)
