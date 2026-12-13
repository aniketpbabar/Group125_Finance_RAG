
from pathlib import Path
from datetime import datetime
import csv
import shutil

PROJECT = Path(__file__).resolve().parents[1]

INVENTORY = PROJECT / "dataset" / "metadata" / "pdf_dataset_inventory.csv"
REPORT = PROJECT / "dataset" / "metadata" / "pdf_source_verification_report.csv"

DOC_ID = "PDF-006"
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")


def backup(path, label):
    target = path.with_name(
        f"{path.stem}_before_{label}_{timestamp}{path.suffix}"
    )
    shutil.copy2(path, target)
    print("Backup:", target)


def update_csv(path, updates):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)

    if not fields or "document_id" not in fields:
        raise ValueError(f"Invalid CSV: {path}")

    found = False
    for row in rows:
        if row["document_id"] == DOC_ID:
            found = True
            for key, value in updates.items():
                if key in fields:
                    row[key] = value

    if not found:
        raise ValueError(f"{DOC_ID} not found in {path}")

    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


backup(INVENTORY, "pdf006_content_review")
backup(REPORT, "pdf006_content_review")

update_csv(
    INVENTORY,
    {
        "source_authenticity":
            "CONTENT EQUIVALENCE CONFIRMED - SHA256 DIFFERENT",
        "review_notes":
            "Official RBI NSFE 2020-2025 PDF compared with dataset copy. "
            "Official PDF has 51 pages; dataset PDF has 47 pages. "
            "Overall extracted-text similarity is 97.86%. "
            "25 non-empty pages matched exactly after sequence alignment. "
            "Three selected differing page pairs were visually confirmed "
            "by the reviewer as matching. Pagination and extraction "
            "differences exist. SHA-256 differs; byte identity not "
            "established. Ingestion approval remains pending."
    }
)

update_csv(
    REPORT,
    {
        "local_file_comparison":
            "CONTENT EQUIVALENCE SUPPORTED - 97.86% TEXT SIMILARITY; "
            "SELECTED VISUAL COMPARISONS MATCH; SHA256 DIFFERENT",
        "authenticity_decision":
            "CONTENT EQUIVALENCE CONFIRMED; BYTE IDENTITY NOT ESTABLISHED",
        "notes":
            "Official RBI copy: 51 pages. Dataset copy: 47 pages. "
            "Extracted-text similarity: 97.86%. "
            "25 exact non-empty page matches after alignment. "
            "Selected page pairs visually confirmed matching. "
            "Pagination and extraction differences exist. "
            "SHA-256 differs. Ingestion remains unapproved."
    }
)

print("\nPDF-006 CONTENT REVIEW RECORDED")
print("================================")
print("Text similarity: 97.86%")
print("Selected visual comparisons: MATCH")
print("SHA-256: DIFFERENT")
print("Content equivalence: CONFIRMED")
print("Ingestion: NOT YET APPROVED")

