
from pathlib import Path
from datetime import datetime
import csv
import shutil

PROJECT = Path(__file__).resolve().parents[1]

INVENTORY = PROJECT / "dataset" / "metadata" / "pdf_dataset_inventory.csv"
REPORT = PROJECT / "dataset" / "metadata" / "pdf_source_verification_report.csv"

DOC_ID = "PDF-003"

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
        fieldnames = reader.fieldnames
        rows = list(reader)

    if not fieldnames:
        raise ValueError(f"Missing CSV headers: {path}")

    if "document_id" not in fieldnames:
        raise ValueError(f"document_id column missing: {path}")

    found = False
    for row in rows:
        if row["document_id"] == DOC_ID:
            found = True
            for column, value in updates.items():
                if column in fieldnames:
                    row[column] = value

    if not found:
        raise ValueError(f"{DOC_ID} not found in {path}")

    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


backup(INVENTORY, "pdf003_content_review")
backup(REPORT, "pdf003_content_review")

update_csv(
    INVENTORY,
    {
        "source_authenticity":
            "CONTENT MATCHED AGAINST OFFICIAL RBI COPY - SHA256 DIFFERENT",
        "review_notes":
            "Official RBI copy compared with dataset copy. "
            "Both contain 50 pages. Extracted text identical on all pages. "
            "All eight pages without extracted text visually reviewed "
            "and confirmed matching. SHA-256 differs; byte identity "
            "not established. Content review completed; ingestion pending."
    }
)

update_csv(
    REPORT,
    {
        "local_file_comparison":
            "50-PAGE TEXT MATCH + VISUAL MATCH; SHA256 DIFFERENT",
        "authenticity_decision":
            "CONTENT MATCH CONFIRMED; BYTE IDENTITY NOT ESTABLISHED",
        "notes":
            "Official RBI copy and dataset copy have identical extracted "
            "text across all 50 pages. The eight pages without extracted "
            "text were visually reviewed and confirmed matching. "
            "SHA-256 hashes differ. Do not describe as byte-identical. "
            "Ingestion approval remains pending."
    }
)

print("\nPDF-003 CONTENT REVIEW RECORDED")
print("================================")
print("Extracted text: MATCH")
print("Visual review: MATCH")
print("SHA-256: DIFFERENT")
print("Content review: COMPLETED")
print("Ingestion: NOT YET APPROVED")
