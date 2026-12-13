
from pathlib import Path
import csv
import shutil
from datetime import datetime

PROJECT = Path(__file__).resolve().parents[1]
METADATA = PROJECT / "dataset" / "metadata"

INVENTORY = METADATA / "pdf_dataset_inventory.csv"
REPORT = METADATA / "pdf_source_verification_report.csv"

EXPECTED_HASH = (
    "7D010709E412CDC248C7C88E57F04A38848E2BC5E508055010B8A3EBA53DCA12"
)

def update_file(path, updates, prefix):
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
        if row["document_id"] == "PDF-004":
            # Verify the inventory hash before changing status.
            if path == INVENTORY:
                actual_hash = row["sha256"].strip().upper()
                if actual_hash != EXPECTED_HASH:
                    raise ValueError(
                        "PDF-004 inventory hash does not match "
                        "the confirmed comparison hash."
                    )

            for key, value in updates.items():
                row[key] = value
            found = True

    if not found:
        raise ValueError("PDF-004 not found in " + str(path))

    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    return backup

inventory_updates = {
    "source_authenticity": "VERIFIED - SHA256 MATCH WITH OFFICIAL NSE COPY",
    "review_notes": (
        "Local PDF SHA-256 exactly matches the PDF downloaded "
        "from the official NSE annual reports page. "
        "SHA-256: " + EXPECTED_HASH
    )
}

report_updates = {
    "local_file_comparison": "SHA256 MATCH",
    "authenticity_decision": "VERIFIED",
    "notes": (
        "Local PDF SHA-256 exactly matches the PDF downloaded "
        "from the official NSE annual reports page. "
        "Comparison date: 11 December 2026. "
        "SHA-256: " + EXPECTED_HASH
    )
}

inventory_backup = update_file(
    INVENTORY,
    inventory_updates,
    "inventory_before_pdf004_verification_"
)

report_backup = update_file(
    REPORT,
    report_updates,
    "verification_before_pdf004_verification_"
)

print("PDF-004 VERIFICATION FINALIZATION")
print("=================================")
print("Inventory authenticity: VERIFIED")
print("Verification report: SHA256 MATCH")
print("Content review: PENDING")
print("Ingestion status: NOT YET APPROVED")
print("Inventory backup:", inventory_backup)
print("Report backup:", report_backup)
