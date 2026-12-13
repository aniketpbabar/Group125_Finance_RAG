
from pathlib import Path
import csv

PROJECT = Path(__file__).resolve().parents[1]
METADATA = PROJECT / "dataset" / "metadata"

FILES = [
    "pdf_dataset_inventory.csv",
    "pdf_source_verification_report.csv",
]

SEARCH_TERMS = [
    "PDF-001",
    "1 Anual Report 2025-2026",
]


for filename in FILES:
    path = METADATA / filename

    print("\n" + "=" * 70)
    print(filename)
    print("=" * 70)

    if not path.exists():
        print("FILE NOT FOUND:", path)
        continue

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        print("Columns:")
        print(reader.fieldnames)

        print("\nMatching PDF-001 records:")

        found = False

        for row in reader:
            row_text = " ".join(str(v) for v in row.values())

            if any(term.lower() in row_text.lower()
                   for term in SEARCH_TERMS):
                found = True
                for key, value in row.items():
                    print(f"{key}: {value}")
                print("-" * 50)

        if not found:
            print("No matching record found.")
