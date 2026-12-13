
from pathlib import Path
from datetime import datetime
from difflib import SequenceMatcher
import hashlib
import csv
import shutil

from pypdf import PdfReader


# ============================================================
# PROJECT PATHS
# ============================================================

PROJECT = Path(__file__).resolve().parents[1]

VERIFY = PROJECT / "verification"

LONG_DIR = PROJECT / "dataset" / "long_pdfs"
SHORT_DIR = PROJECT / "dataset" / "short_pdfs"

METADATA = PROJECT / "dataset" / "metadata"

INVENTORY = METADATA / "pdf_dataset_inventory.csv"
REPORT = METADATA / "pdf_source_verification_report.csv"

OUTPUT = VERIFY / "batch_pdf007_pdf011_results.csv"

TIMESTAMP = datetime.now().strftime("%Y%m%d_%H%M%S")


# ============================================================
# EXPLICIT OFFICIAL-TO-DATASET MAPPING
# ============================================================

PAIRS = [
    (
        "PDF-007",
        "Q3FY26_Corporate_Earnings_Review_20260305120652.pdf",
        LONG_DIR / "7 Q3FY26_Corporate_Earnings_Review_20260305120652.pdf",
    ),
    (
        "PDF-008",
        "01ART251120262D0A0E09158A40FBABE37BEE6618B640.pdf",
        LONG_DIR / "State of the Economy.pdf",
    ),
    (
        "PDF-009",
        "06AR170220234F6C8483885247D8A53813FB5A2A231E.pdf",
        SHORT_DIR / "Disentangling the Impact of US Monetary Policy on Indian Financial Markets.pdf",
    ),
    (
        "PDF-010",
        "03ART25112026737247FB05924615BE68DA8C4C5B4B08.pdf",
        SHORT_DIR / "Performance of the NBFC Sector during 2025–26.pdf",
    ),
    (
        "PDF-011",
        "02ART2511202681048F1BB6144EBC84BD0EDEB77737C8.pdf",
        SHORT_DIR / "Shifting Drivers of Imported Inflation.pdf",
    ),
]


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def calculate_hash(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)

    return digest.hexdigest().upper()


def extract_pdf(path):
    reader = PdfReader(str(path))

    pages = []

    for page in reader.pages:
        text = page.extract_text() or ""
        pages.append(" ".join(text.split()))

    return len(reader.pages), pages


def read_csv(path):
    with path.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        reader = csv.DictReader(file)
        return reader.fieldnames, list(reader)


def write_csv(path, fields, rows):
    with path.open(
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fields,
            extrasaction="ignore"
        )

        writer.writeheader()
        writer.writerows(rows)


# ============================================================
# MAIN VERIFICATION
# ============================================================

def main():

    print("BATCH VERIFICATION: PDF-007 TO PDF-011")
    print("=" * 60)

    # --------------------------------------------------------
    # STEP 1: CHECK ALL REQUIRED FILES
    # --------------------------------------------------------

    required = [
        INVENTORY,
        REPORT,
    ]

    for document_id, official_name, dataset_path in PAIRS:
        required.append(VERIFY / official_name)
        required.append(dataset_path)

    missing = [
        path for path in required
        if not path.exists()
    ]

    if missing:
        print("\nMISSING FILES:")

        for path in missing:
            print(path)

        print("\nNo metadata was changed.")
        return

    print("\nAll required files found.")

    # --------------------------------------------------------
    # STEP 2: READ METADATA
    # --------------------------------------------------------

    inventory_fields, inventory_rows = read_csv(INVENTORY)
    report_fields, report_rows = read_csv(REPORT)

    # Preserve the existing records for PDF-001 to PDF-006.
    protected_ids = {
        f"PDF-{number:03d}"
        for number in range(1, 7)
    }

    protected_inventory = {
        row["document_id"]: dict(row)
        for row in inventory_rows
        if row.get("document_id") in protected_ids
    }

    protected_report = {
        row["document_id"]: dict(row)
        for row in report_rows
        if row.get("document_id") in protected_ids
    }

    results = []

    seen_ids = set()
    seen_dataset_files = set()

    # --------------------------------------------------------
    # STEP 3: COMPARE ALL FIVE PDF PAIRS
    # --------------------------------------------------------

    for document_id, official_name, dataset_path in PAIRS:

        dataset_name = dataset_path.name

        if document_id in seen_ids:
            raise ValueError(
                f"Duplicate document ID: {document_id}"
            )

        if dataset_name in seen_dataset_files:
            raise ValueError(
                f"Dataset file reused: {dataset_name}"
            )

        seen_ids.add(document_id)
        seen_dataset_files.add(dataset_name)

        official_path = VERIFY / official_name

        print("\n" + "-" * 60)
        print(f"Processing {document_id}")
        print(f"Official: {official_name}")
        print(f"Dataset:  {dataset_name}")

        # SHA-256 comparison
        official_hash = calculate_hash(official_path)
        dataset_hash = calculate_hash(dataset_path)

        hash_match = official_hash == dataset_hash

        # PDF page and text extraction
        official_count, official_pages = extract_pdf(
            official_path
        )

        dataset_count, dataset_pages = extract_pdf(
            dataset_path
        )

        official_text = "\n".join(official_pages)
        dataset_text = "\n".join(dataset_pages)

        similarity = (
            SequenceMatcher(
                None,
                official_text,
                dataset_text
            ).ratio() * 100
        )

        # Identify pages with no extractable text
        official_empty = [
            i + 1
            for i, page in enumerate(official_pages)
            if not page
        ]

        dataset_empty = [
            i + 1
            for i, page in enumerate(dataset_pages)
            if not page
        ]

        # Determine comparison status
        if hash_match:
            status = "SHA256 MATCH - BYTE IDENTICAL"

        elif official_count != dataset_count:
            status = "HASH DIFFERENT - PAGE COUNT DIFFERENT"

        else:
            status = "HASH DIFFERENT - CONTENT REVIEW REQUIRED"

        result = {
            "document_id": document_id,
            "official_filename": official_name,
            "dataset_filename": dataset_name,
            "official_sha256": official_hash,
            "dataset_sha256": dataset_hash,
            "sha256_match": hash_match,
            "official_pages": official_count,
            "dataset_pages": dataset_count,
            "text_similarity_percent": round(similarity, 2),
            "official_no_text_pages": str(official_empty),
            "dataset_no_text_pages": str(dataset_empty),
            "verification_status": status,
        }

        results.append(result)

        print(f"SHA-256 match: {hash_match}")
        print(
            f"Pages: Official={official_count}, "
            f"Dataset={dataset_count}"
        )
        print(f"Text similarity: {similarity:.2f}%")
        print(f"Status: {status}")

    # --------------------------------------------------------
    # STEP 4: VALIDATE METADATA RECORDS
    # --------------------------------------------------------

    print("\nValidating metadata records...")

    for result in results:

        document_id = result["document_id"]

        inv_matches = [
            row for row in inventory_rows
            if row.get("document_id") == document_id
        ]

        rep_matches = [
            row for row in report_rows
            if row.get("document_id") == document_id
        ]

        if len(inv_matches) != 1:
            raise ValueError(
                f"Inventory record missing or duplicated: "
                f"{document_id}"
            )

        if len(rep_matches) != 1:
            raise ValueError(
                f"Verification report record missing or duplicated: "
                f"{document_id}"
            )

        if (
            inv_matches[0].get("filename")
            != result["dataset_filename"]
        ):
            raise ValueError(
                f"Inventory filename mismatch for {document_id}. "
                f"Expected: {result['dataset_filename']}; "
                f"Found: {inv_matches[0].get('filename')}"
            )

    # --------------------------------------------------------
    # STEP 5: WRITE DETAILED COMPARISON REPORT
    # --------------------------------------------------------

    result_fields = list(results[0].keys())

    write_csv(
        OUTPUT,
        result_fields,
        results
    )

    print("\nDetailed comparison report created:")
    print(OUTPUT)

    # --------------------------------------------------------
    # STEP 6: CREATE BACKUPS
    # --------------------------------------------------------

    inventory_backup = INVENTORY.with_name(
        f"pdf_dataset_inventory_before_batch_{TIMESTAMP}.csv"
    )

    report_backup = REPORT.with_name(
        f"pdf_source_verification_report_before_batch_{TIMESTAMP}.csv"
    )

    shutil.copy2(
        INVENTORY,
        inventory_backup
    )

    shutil.copy2(
        REPORT,
        report_backup
    )

    print("\nMetadata backups created.")

    # --------------------------------------------------------
    # STEP 7: UPDATE PDF-007 TO PDF-011 ONLY
    # --------------------------------------------------------

    for result in results:

        document_id = result["document_id"]

        inv = next(
            row for row in inventory_rows
            if row["document_id"] == document_id
        )

        rep = next(
            row for row in report_rows
            if row["document_id"] == document_id
        )

        note = (
            f"Batch comparison {TIMESTAMP}. "
            f"Official file: {result['official_filename']}. "
            f"Dataset file: {result['dataset_filename']}. "
            f"SHA-256 match: {result['sha256_match']}. "
            f"Page counts: {result['official_pages']} / "
            f"{result['dataset_pages']}. "
            f"Extracted-text similarity: "
            f"{result['text_similarity_percent']}%. "
            f"Official no-text pages: "
            f"{result['official_no_text_pages']}. "
            f"Dataset no-text pages: "
            f"{result['dataset_no_text_pages']}. "
            f"Result: {result['verification_status']}. "
            "Content review and ingestion approval "
            "not automatically changed."
        )

        if result["sha256_match"]:

            inv["source_authenticity"] = (
                "AUTHENTICITY VERIFIED - SHA256 MATCH"
            )

            rep["identity_status"] = (
                "SHA256 MATCH CONFIRMED"
            )

            rep["local_file_comparison"] = (
                "SHA256 MATCH - BYTE IDENTICAL"
            )

            rep["authenticity_decision"] = (
                "AUTHENTICITY VERIFIED - BYTE IDENTICAL"
            )

        else:

            inv["source_authenticity"] = (
                "PENDING CONTENT REVIEW - SHA256 DIFFERENT"
            )

            rep["identity_status"] = (
                "OFFICIAL FILE COMPARED; SHA256 DIFFERENT"
            )

            rep["local_file_comparison"] = (
                f"HASH DIFFERENT; TEXT SIMILARITY "
                f"{result['text_similarity_percent']}%; "
                "REVIEW REQUIRED"
            )

            rep["authenticity_decision"] = (
                "PENDING - CONTENT EQUIVALENCE NOT CONFIRMED"
            )

        inv["review_notes"] = note
        rep["notes"] = note

    # --------------------------------------------------------
    # STEP 8: CONFIRM PDF-001 TO PDF-006 ARE UNCHANGED
    # --------------------------------------------------------

    for document_id, original in protected_inventory.items():

        current = next(
            row for row in inventory_rows
            if row.get("document_id") == document_id
        )

        if current != original:
            raise RuntimeError(
                f"Protected inventory record changed: {document_id}"
            )

    for document_id, original in protected_report.items():

        current = next(
            row for row in report_rows
            if row.get("document_id") == document_id
        )

        if current != original:
            raise RuntimeError(
                f"Protected verification record changed: {document_id}"
            )

    # --------------------------------------------------------
    # STEP 9: SAVE METADATA
    # --------------------------------------------------------

    write_csv(
        INVENTORY,
        inventory_fields,
        inventory_rows
    )

    write_csv(
        REPORT,
        report_fields,
        report_rows
    )

    # --------------------------------------------------------
    # STEP 10: FINAL SUMMARY
    # --------------------------------------------------------

    matches = sum(
        result["sha256_match"]
        for result in results
    )

    differences = len(results) - matches

    print("\n" + "=" * 60)
    print("BATCH VERIFICATION COMPLETE")
    print("=" * 60)

    print(f"Documents compared: {len(results)}")
    print(f"SHA-256 matches: {matches}")
    print(f"Hash differences: {differences}")

    print("\nProtected records PDF-001 to PDF-006: UNCHANGED")
    print("Content-review fields: PRESERVED")
    print("Ingestion approval: NOT GRANTED AUTOMATICALLY")

    print("\nBACKUPS:")
    print(inventory_backup)
    print(report_backup)

    print("\nDETAILED REPORT:")
    print(OUTPUT)

    print("\nNext step: Review any SHA-256 differences individually.")


if __name__ == "__main__":
    main()
