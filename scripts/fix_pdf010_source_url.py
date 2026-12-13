
from pathlib import Path
import csv
import shutil
from datetime import datetime

PROJECT = Path(__file__).resolve().parents[1]

INVENTORY = (
    PROJECT / "dataset" / "metadata"
    / "pdf_dataset_inventory.csv"
)

BACKUP = INVENTORY.with_name(
    "pdf_dataset_inventory_before_pdf010_fix_"
    + datetime.now().strftime("%Y%m%d_%H%M%S")
    + ".csv"
)

CORRECT_URL = (
    "https://www.rbi.org.in/Scripts/"
    "BS_ViewBulletin.aspx?Id=24589"
)

shutil.copy2(INVENTORY, BACKUP)

with INVENTORY.open(
    "r", encoding="utf-8-sig", newline=""
) as file:
    reader = csv.DictReader(file)
    fields = reader.fieldnames
    rows = list(reader)

updated = False

for row in rows:
    if row["document_id"] == "PDF-010":
        row["source_url"] = CORRECT_URL
        row["review_notes"] = (
            row.get("review_notes", "")
            + " Official RBI article URL corrected."
        ).strip()
        updated = True

if updated:
    with INVENTORY.open(
        "w", encoding="utf-8-sig", newline=""
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

print("PDF-010 SOURCE URL CORRECTION")
print("=============================")
print("Updated:", updated)
print("Correct URL:", CORRECT_URL)
print("Authenticity status unchanged.")
print("Ingestion status unchanged.")
print("Backup:", BACKUP)
