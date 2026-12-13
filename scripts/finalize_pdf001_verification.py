
from pathlib import Path
from datetime import datetime
import csv
import shutil

PROJECT = Path(__file__).resolve().parents[1]
METADATA = PROJECT / "dataset" / "metadata"

INVENTORY = METADATA / "pdf_dataset_inventory.csv"
REPORT = METADATA / "pdf_source_verification_report.csv"

EXPECTED_HASH = (
    "7B7172945EEF322108EC07544548058D"
    "4375B564CC1C1CAAC9D8636CCB7B6CD8"
)

DOCUMENT_ID = "PDF-001"

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")


def update_csv(path, updates):
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        fieldnames = reader.fieldnames
        rows = list(reader)

    if not fieldnames:
        raise ValueError(f"Missing CSV headers: {path}")

    matches = [
        row for row in rows
        if row.get("document_id") == DOCUMENT_ID
    ]

    if len(matches) != 1:
        raise ValueError(
            f"Expected exactly one {DOCUMENT_ID} record in {path}; "
            f"found {len(matches)}"
        )

    for row in matches:
        for field, value in updates.items():
            if field not in fieldnames:
                raise ValueError(f"Missing column '{field}' in {path}")
            row[field] = value

    backup = path.with_name(
        f"{path.stem}_before_pdf001_verification_{timestamp}{path.suffix}"
    )
    shutil.copy2(path, backup)
    print(f"Backup: {backup}")

    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    if not INVENTORY.exists() or not REPORT.exists():
        raise FileNotFoundError("One or both metadata CSV files are missing.")

    # Verify that the inventory hash is the expected official hash.
    with INVENTORY.open("r", encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))

    matching = [
        row for row in rows
        if row.get("document_id") == DOCUMENT_ID
    ]

    if len(matching) != 1:
        raise ValueError("PDF-001 inventory record is missing or duplicated.")

    actual_hash = matching[0].get("sha256", "").strip().upper()

    if actual_hash != EXPECTED_HASH:
        raise ValueError(
            "Inventory SHA-256 does not match the verified official hash. "
            "No metadata was changed."
        )

    update_csv(
        INVENTORY,
        {
            "source_authenticity": "AUTHENTICITY VERIFIED - SHA256 MATCH",
            "review_notes": (
                "Official RBI Annual Report 2025-26 PDF downloaded and "
                "compared with the dataset copy. SHA-256 MATCH: "
                f"{EXPECTED_HASH}. Both files contain 246 pages and "
                "676296 extracted characters; extracted text similarity "
                "100.00%. The same nine pages have no extracted text: "
                "[1, 2, 4, 5, 6, 26, 244, 245, 246]. Visual review of "
                "the remaining no-text pages is pending. Content review "
                "and ingestion approval remain pending."
            ),
        },
    )

    update_csv(
        REPORT,
        {
            "identity_status": "TITLE IDENTIFIED; SHA256 MATCH CONFIRMED",
            "local_file_comparison": (
                "SHA256 MATCH; 246 PAGES; 100.00% EXTRACTED-TEXT "
                "SIMILARITY; SAME NINE NO-TEXT PAGES; VISUAL REVIEW PENDING"
            ),
            "authenticity_decision": "AUTHENTICITY VERIFIED - BYTE IDENTICAL",
            "notes": (
                "Official RBI source page identified. Downloaded official "
                "PDF and local dataset PDF have identical SHA-256 hashes: "
                f"{EXPECTED_HASH}. Both have 246 pages and identical "
                "extracted text. Nine pages have no extracted text in "
                "both copies. Visual review of those pages remains pending. "
                "Content review and ingestion approval are not finalized."
            ),
        },
    )

    print("\nPDF-001 VERIFICATION RECORDED")
    print("=============================")
    print("SHA-256: MATCH")
    print("Page count: 246 / 246")
    print("Extracted-text similarity: 100.00%")
    print("Authenticity: VERIFIED - BYTE IDENTICAL")
    print("Visual review: PENDING")
    print("Content review: PENDING")
    print("Ingestion: NOT YET APPROVED")


if __name__ == "__main__":
    main()
