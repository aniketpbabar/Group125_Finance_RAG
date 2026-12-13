
from pathlib import Path
import csv
from pypdf import PdfReader

PROJECT = Path(__file__).resolve().parents[1]

DATASET = PROJECT / "dataset"
META = DATASET / "metadata"

INVENTORY = META / "pdf_dataset_inventory.csv"
OUTPUT = META / "pdf_embedded_metadata_report.csv"

with INVENTORY.open(
    "r", encoding="utf-8-sig", newline=""
) as file:
    records = list(csv.DictReader(file))

results = []

for record in records:
    category = record["category"]
    filename = record["filename"]

    folder_mapping = {
    "long_pdf": "long_pdfs",
    "short_pdf": "short_pdfs"
    }
    
    folder_name = folder_mapping.get(category)
    
    if not folder_name:
        result["metadata_status"] = (
            f"UNKNOWN CATEGORY: {category}"
            )
        results.append(result)
        continue
    
    pdf_path = DATASET / folder_name / filename

    result = {
        "document_id": record["document_id"],
        "filename": filename,
        "embedded_title": "",
        "embedded_author": "",
        "creation_date": "",
        "modification_date": "",
        "metadata_status": ""
    }

    try:
        reader = PdfReader(str(pdf_path))
        metadata = reader.metadata

        if metadata:
            result["embedded_title"] = str(
                metadata.title or ""
            ).strip()

            result["embedded_author"] = str(
                metadata.author or ""
            ).strip()

            result["creation_date"] = str(
                metadata.creation_date or ""
            )

            result["modification_date"] = str(
                metadata.modification_date or ""
            )

        result["metadata_status"] = "READ SUCCESSFUL"

    except Exception as error:
        result["metadata_status"] = (
            f"ERROR: {str(error)[:150]}"
        )

    results.append(result)

fields = [
    "document_id",
    "filename",
    "embedded_title",
    "embedded_author",
    "creation_date",
    "modification_date",
    "metadata_status"
]

with OUTPUT.open(
    "w", encoding="utf-8-sig", newline=""
) as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)

print("PDF EMBEDDED METADATA REPORT")
print("============================")

for row in results:
    print(f"\n{row['document_id']}: {row['filename']}")
    print(f"Title: {row['embedded_title']}")
    print(f"Author: {row['embedded_author']}")
    print(f"Status: {row['metadata_status']}")

print(f"\nReport saved: {OUTPUT}")
