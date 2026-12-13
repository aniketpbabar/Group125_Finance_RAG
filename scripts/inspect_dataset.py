
import fitz
import pandas as pd
from PIL import Image
from pathlib import Path
from datetime import datetime

PROJECT = Path(r"D:\BITS\NLP_Applications\Group125_Finance_RAG")

SOURCE = PROJECT / "dataset" / "pending_review"
OUTPUT = PROJECT / "dataset" / "metadata"

OUTPUT.mkdir(parents=True, exist_ok=True)

records = []

SUPPORTED = {".pdf", ".png", ".jpg", ".jpeg", ".txt"}

files = [
    f for f in SOURCE.rglob("*")
    if f.is_file() and f.suffix.lower() in SUPPORTED
]

print("=" * 65)
print("GROUP 125 - COMPLETE DATASET INSPECTION")
print("=" * 65)

for file in files:

    ext = file.suffix.lower()

    record = {
        "File Name": file.name,
        "File Type": ext,
        "File Size KB": round(file.stat().st_size / 1024, 2),
        "Page Count": "",
        "Classification": "",
        "Dimensions": "",
        "Readable Content": "",
        "Status": "Pending",
        "Inspection Date": datetime.now().strftime("%Y-%m-%d")
    }

    try:

        if ext == ".pdf":

            doc = fitz.open(file)
            pages = len(doc)

            readable = sum(
                1 for page in doc
                if page.get_text("text").strip()
            )

            record["Page Count"] = pages

            # Operational classification only:
            record["Classification"] = (
                "Long PDF" if pages >= 20 else "Short PDF"
            )

            record["Readable Content"] = (
                f"{readable}/{pages} pages contain text"
            )

            record["Status"] = (
                "Readable" if readable > 0 else "OCR required"
            )

            doc.close()

        elif ext in {".png", ".jpg", ".jpeg"}:

            with Image.open(file) as img:
                record["Dimensions"] = (
                    f"{img.width} x {img.height}"
                )

                record["Status"] = "Image detected"

        elif ext == ".txt":

            content = file.read_text(
                encoding="utf-8",
                errors="replace"
            )

            record["Readable Content"] = (
                f"{len(content)} characters"
            )

            record["Status"] = (
                "Readable" if content.strip() else "Empty"
            )

        print(
            f"{file.name} | "
            f"{record['File Type']} | "
            f"{record['Status']}"
        )

    except Exception as error:

        record["Status"] = f"ERROR: {error}"
        print("ERROR:", file.name, error)

    records.append(record)

if records:

    df = pd.DataFrame(records)

    output = OUTPUT / "complete_dataset_inventory.csv"

    df.to_csv(
        output,
        index=False,
        encoding="utf-8-sig"
    )

    print("\nINSPECTION COMPLETED")
    print("Total files:", len(records))
    print("\nFile type summary:")
    print(df["File Type"].value_counts().to_string())

    print("\nInventory saved:", output)

else:
    print("No supported files found.")
    print("Check your pending_review folder.")
