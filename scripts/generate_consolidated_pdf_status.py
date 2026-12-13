
from pathlib import Path
import csv

PROJECT = Path(__file__).resolve().parents[1]

METADATA = PROJECT / "dataset" / "metadata"
VERIFY = PROJECT / "verification"

INVENTORY = METADATA / "pdf_dataset_inventory.csv"
VERIFICATION = METADATA / "pdf_source_verification_report.csv"
BATCH_RESULTS = VERIFY / "batch_pdf007_pdf011_results.csv"

OUTPUT_CSV = METADATA / "consolidated_pdf_verification_status.csv"
OUTPUT_TXT = METADATA / "consolidated_pdf_verification_summary.txt"


def read_csv(path):
    if not path.exists():
        raise FileNotFoundError(path)

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows):
    fields = list(rows[0].keys())

    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    print("CONSOLIDATED PDF VERIFICATION REPORT")
    print("=" * 60)

    inventory = read_csv(INVENTORY)
    verification = read_csv(VERIFICATION)
    batch = read_csv(BATCH_RESULTS)

    inv_map = {r["document_id"]: r for r in inventory}
    ver_map = {r["document_id"]: r for r in verification}
    batch_map = {r["document_id"]: r for r in batch}

    results = []

    for document_id in sorted(
        inv_map,
        key=lambda x: int(x.split("-")[1])
    ):
        inv = inv_map[document_id]
        ver = ver_map.get(document_id, {})
        bat = batch_map.get(document_id, {})

        authenticity = inv.get("source_authenticity", "").strip()
        content_review = inv.get("content_review", "").strip()
        ingestion = inv.get("ingestion_status", "").strip()

        # SHA-256 result from batch comparison, where available.
        sha_match = bat.get("sha256_match", "").strip().lower()

        if sha_match == "true":
            comparison = "BYTE IDENTICAL - SHA256 MATCH"
        elif sha_match == "false":
            comparison = "HASH DIFFERENT - CONTENT REVIEW REQUIRED"
        else:
            comparison = ver.get("local_file_comparison", "").strip()

        # Preserve the distinction between source comparison
        # and the separate content-review milestone.
        if "SHA256 MATCH" in authenticity.upper():
            source_status = "BYTE-IDENTICAL SOURCE VERIFIED"
        elif "CONTENT MATCHED" in authenticity.upper():
            source_status = "CONTENT COMPARISON RECORDED - HASH DIFFERENT"
        elif "CONTENT EQUIVALENCE CONFIRMED" in authenticity.upper():
            source_status = "CONTENT EQUIVALENCE RECORDED - HASH DIFFERENT"
        else:
            source_status = "REVIEW REQUIRED"

        results.append({
            "document_id": document_id,
            "filename": inv.get("filename", ""),
            "page_count": inv.get("page_count", ""),
            "source_url": inv.get("source_url", ""),
            "source_authenticity": authenticity,
            "source_comparison_status": source_status,
            "sha256_batch_result": sha_match,
            "comparison_details": comparison,
            "content_review": content_review,
            "ingestion_status": ingestion,
            "verification_notes": ver.get("notes", ""),
        })

    write_csv(OUTPUT_CSV, results)

    total = len(results)

    byte_identical = sum(
        "SHA256 MATCH" in r["source_authenticity"].upper()
        for r in results
    )

    content_equivalence = sum(
        any(term in r["source_authenticity"].upper()
            for term in ("CONTENT MATCHED", "CONTENT EQUIVALENCE CONFIRMED"))
        for r in results
    )

    content_completed = sum(
        r["content_review"].upper() not in ("", "PENDING")
        for r in results
    )

    ingestion_approved = sum(
        "APPROVED" in r["ingestion_status"].upper()
        and "NOT YET APPROVED" not in r["ingestion_status"].upper()
        and "NOT APPROVED" not in r["ingestion_status"].upper()
        for r in results
    )

    summary = [
        "CONSOLIDATED PDF VERIFICATION SUMMARY",
        "=" * 60,
        f"Total PDFs: {total}",
        f"Byte-identical SHA-256 matches: {byte_identical}",
        f"Content-equivalence records with differing hashes: {content_equivalence}",
        f"Content reviews completed: {content_completed}",
        f"Ingestion-approved documents: {ingestion_approved}",
        "",
        "CONTENT REVIEW STATUS:",
    ]

    for r in results:
        summary.append(
            f"{r['document_id']}: {r['content_review'] or 'UNRECORDED'}"
        )

    summary += [
        "",
        "INGESTION STATUS:",
    ]

    for r in results:
        summary.append(
            f"{r['document_id']}: {r['ingestion_status'] or 'UNRECORDED'}"
        )

    summary += [
        "",
        "IMPORTANT:",
        "Source authenticity comparison is separate from content review.",
        "Content equivalence does not mean byte identity.",
        "No content-review or ingestion status was changed.",
        "This script only reads source metadata and creates reports.",
        "",
        f"Detailed CSV: {OUTPUT_CSV}",
    ]

    OUTPUT_TXT.write_text("\n".join(summary), encoding="utf-8")

    print("\nREPORT GENERATED SUCCESSFULLY")
    print("=" * 60)
    print(f"Total PDFs: {total}")
    print(f"Byte-identical matches: {byte_identical}")
    print(f"Content-equivalence records: {content_equivalence}")
    print(f"Content reviews completed: {content_completed}")
    print(f"Ingestion approved: {ingestion_approved}")

    print("\nOUTPUT FILES:")
    print(OUTPUT_CSV)
    print(OUTPUT_TXT)

    print("\nOriginal metadata files were not modified.")


if __name__ == "__main__":
    main()
