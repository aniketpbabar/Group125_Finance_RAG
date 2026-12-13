
from pathlib import Path
import csv
import hashlib

try:
    from pypdf import PdfReader
except ImportError:
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        raise SystemExit(
            "PDF library missing. Install it using: "
            "pip install pypdf"
        )

PROJECT = Path(__file__).resolve().parents[1]

PDF_FOLDERS = {
    "long_pdf": PROJECT / "dataset" / "long_pdfs",
    "short_pdf": PROJECT / "dataset" / "short_pdfs",
}

OUTPUT_DIR = PROJECT / "dataset" / "metadata"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def calculate_sha256(file_path):
    digest = hashlib.sha256()

    with file_path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)

    return digest.hexdigest()

rows = []

for category, folder in PDF_FOLDERS.items():

    if not folder.exists():
        print(f"WARNING: Folder not found: {folder}")
        continue

    for pdf_file in sorted(folder.glob("*.pdf")):

        row = {
            "document_id": f"PDF-{len(rows) + 1:03d}",
            "filename": pdf_file.name,
            "category": category,
            "file_size_kb": round(pdf_file.stat().st_size / 1024, 2),
            "page_count": "",
            "pdf_title": "",
            "pdf_author": "",
            "publication_date": "",
            "source_url": "",
            "sha256": "",
            "file_validation": "PENDING",
            "source_authenticity": "PENDING SOURCE VERIFICATION",
            "content_review": "PENDING",
            "ingestion_status": "NOT YET APPROVED",
            "review_notes": "",
        }

        try:
            reader = PdfReader(str(pdf_file))

            row["page_count"] = len(reader.pages)

            metadata = reader.metadata

            if metadata:
                row["pdf_title"] = metadata.title or ""
                row["pdf_author"] = metadata.author or ""

            row["sha256"] = calculate_sha256(pdf_file)

            if reader.is_encrypted:
                row["file_validation"] = "ENCRYPTED - REVIEW"
            elif len(reader.pages) == 0:
                row["file_validation"] = "EMPTY PDF - REVIEW"
            else:
                row["file_validation"] = "BASIC CHECK PASS"

        except Exception as error:
            row["file_validation"] = "READ ERROR"
            row["review_notes"] = str(error)

        rows.append(row)

        print(
            f'{row["filename"]} | '
            f'{row["page_count"]} pages | '
            f'{row["file_validation"]}'
        )

output_file = OUTPUT_DIR / "pdf_dataset_inventory.csv"

fieldnames = [
    "document_id",
    "filename",
    "category",
    "file_size_kb",
    "page_count",
    "pdf_title",
    "pdf_author",
    "publication_date",
    "source_url",
    "sha256",
    "file_validation",
    "source_authenticity",
    "content_review",
    "ingestion_status",
    "review_notes",
]

with output_file.open(
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("\nPDF INVENTORY COMPLETED")
print("=======================")
print(f"PDF files inventoried: {len(rows)}")
print(f"Output: {output_file}")
