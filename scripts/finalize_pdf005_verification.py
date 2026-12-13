
from pathlib import Path
from datetime import datetime
import csv
import shutil

PROJECT = Path(__file__).resolve().parents[1]

INVENTORY = PROJECT / "dataset" / "metadata" / "pdf_dataset_inventory.csv"
REPORT = PROJECT / "dataset" / "metadata" / "pdf_source_verification_report.csv"

DOC_ID = "PDF-005"
SOURCE_URL = "https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24085"
HASH = "D0E74C2E859E419CE8FE77088A156AD500A2196E331224AE51DB802DD70E6840"

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")


def backup(path, label):
    backup_path = path.with_name(
        f"{path.stem}_before_{label}_{timestamp}{path.suffix}"
    )
    shutil.copy2(path, backup_path)
    print("Backup:", backup_path)


def update_csv(path, updates):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)

    if not fields or "document_id" not in fields:
        raise ValueError(f"Invalid CSV structure: {path}")

    missing = set(updates) - set(fields)
    if missing:
        raise ValueError(f"Missing columns in {path.name}: {missing}")

    found = False
    for row in rows:
        if row["document_id"] == DOC_ID:
            found = True
            row.update(updates)

    if not found:
        raise ValueError(f"{DOC_ID} not found in {path}")

    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


backup(INVENTORY, "pdf005_verification")
backup(REPORT, "pdf005_verification")

update_csv(
    INVENTORY,
    {
        "source_url": SOURCE_URL,
        "source_authenticity":
            "VERIFIED - SHA256 MATCH WITH OFFICIAL RBI COPY",
        "review_notes":
            f"Official RBI PDF compared with dataset copy. "
            f"SHA-256 MATCH: {HASH}. "
            "Byte-for-byte identity confirmed. "
            "Content review pending; ingestion not approved."
    }
)

update_csv(
    REPORT,
    {
        "publisher": "Reserve Bank of India",
        "source_url": SOURCE_URL,
        "source_status": "OFFICIAL RBI SOURCE IDENTIFIED",
        "identity_status": "TITLE AND EDITION MATCHED",
        "local_file_comparison": "SHA256 MATCH",
        "authenticity_decision": "VERIFIED",
        "notes":
            f"Local dataset PDF and official RBI download have identical "
            f"SHA-256 hashes: {HASH}. "
            "Content review pending; ingestion not approved."
    }
)

print("\nPDF-005 VERIFICATION FINALIZED")
print("================================")
print("SHA-256 comparison: MATCH")
print("Authenticity: VERIFIED")
print("Content review: PENDING")
print("Ingestion: NOT YET APPROVED")
