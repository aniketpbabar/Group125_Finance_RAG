
from pathlib import Path
import hashlib
import csv
from difflib import SequenceMatcher
from pypdf import PdfReader

PROJECT = Path(__file__).resolve().parents[1]

OFFICIAL_PDF = (
    PROJECT / "verification" /
    "0AR29052026F5B979AF274E445ABB1593EB226906335.pdf"
)

DATASET_PDF = (
    PROJECT / "dataset" / "long_pdfs" /
    "1 Anual Report 2025-2026.pdf"
)

OUTPUT_CSV = (
    PROJECT / "verification" /
    "pdf001_page_comparison.csv"
)


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest().upper()


def extract_pages(path):
    reader = PdfReader(str(path))
    pages = []

    for page in reader.pages:
        text = page.extract_text() or ""
        pages.append(" ".join(text.split()))

    return pages


def main():
    for path in (OFFICIAL_PDF, DATASET_PDF):
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

    print("PDF-001 COMPARISON")
    print("==================")

    official_hash = sha256(OFFICIAL_PDF)
    dataset_hash = sha256(DATASET_PDF)

    official_pages = extract_pages(OFFICIAL_PDF)
    dataset_pages = extract_pages(DATASET_PDF)

    print(f"Official SHA-256: {official_hash}")
    print(f"Dataset SHA-256:  {dataset_hash}")
    print(f"SHA-256 match:    {official_hash == dataset_hash}")

    print(f"\nOfficial pages: {len(official_pages)}")
    print(f"Dataset pages:  {len(dataset_pages)}")

    official_chars = sum(len(p) for p in official_pages)
    dataset_chars = sum(len(p) for p in dataset_pages)

    print(f"Official extracted characters: {official_chars}")
    print(f"Dataset extracted characters:  {dataset_chars}")

    official_text = "\n".join(official_pages)
    dataset_text = "\n".join(dataset_pages)

    similarity = SequenceMatcher(
        None, official_text, dataset_text
    ).ratio() * 100

    print(f"Whole-document text similarity: {similarity:.2f}%")

    official_empty = [
        i + 1 for i, p in enumerate(official_pages) if not p
    ]
    dataset_empty = [
        i + 1 for i, p in enumerate(dataset_pages) if not p
    ]

    print(f"Official pages with no extracted text: {official_empty}")
    print(f"Dataset pages with no extracted text:  {dataset_empty}")

    rows = []
    for i in range(max(len(official_pages), len(dataset_pages))):
        official_text_page = (
            official_pages[i] if i < len(official_pages) else ""
        )
        dataset_text_page = (
            dataset_pages[i] if i < len(dataset_pages) else ""
        )

        page_similarity = SequenceMatcher(
            None, official_text_page, dataset_text_page
        ).ratio() * 100

        rows.append({
            "page_number": i + 1,
            "official_characters": len(official_text_page),
            "dataset_characters": len(dataset_text_page),
            "similarity_percent": round(page_similarity, 2),
            "official_has_text": bool(official_text_page),
            "dataset_has_text": bool(dataset_text_page),
        })

    with OUTPUT_CSV.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nPage comparison CSV: {OUTPUT_CSV}")
    print("\nLOW-SIMILARITY OR MISSING PAGES")
    print("--------------------------------")

    for row in rows:
        if (
            row["similarity_percent"] < 90
            or not row["official_has_text"]
            or not row["dataset_has_text"]
        ):
            print(row)

    print("\nCOMPARISON COMPLETE")
    print("Content review: NOT YET RECORDED")
    print("Ingestion: NOT YET APPROVED")


if __name__ == "__main__":
    main()
