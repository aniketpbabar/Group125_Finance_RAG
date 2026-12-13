
from pathlib import Path
from PIL import Image
import pytesseract
import csv

BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_DIR = BASE_DIR / "dataset" / "images"
OUTPUT_DIR = BASE_DIR / "dataset" / "metadata"
TEXT_DIR = BASE_DIR / "dataset" / "text_files"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
TEXT_DIR.mkdir(parents=True, exist_ok=True)

# Update if Tesseract is installed elsewhere
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

records = []

for file in sorted(IMAGE_DIR.iterdir()):
    if file.suffix.lower() not in [".png", ".jpg", ".jpeg"]:
        continue

    print(f"Processing: {file.name}")

    try:
        with Image.open(file) as image:
            image = image.convert("RGB")
            extracted_text = pytesseract.image_to_string(
                image,
                lang="eng"
            )

        text_file = TEXT_DIR / f"{file.stem}_OCR.txt"
        text_file.write_text(
            extracted_text,
            encoding="utf-8"
        )

        records.append({
            "filename": file.name,
            "ocr_text": extracted_text.strip(),
            "ocr_characters": len(extracted_text.strip()),
            "status": "SUCCESS" if extracted_text.strip() else "REVIEW"
        })

        print("OCR characters:", len(extracted_text.strip()))

    except Exception as e:
        print("ERROR:", e)

        records.append({
            "filename": file.name,
            "ocr_text": "",
            "ocr_characters": 0,
            "status": f"ERROR: {e}"
        })

with open(
    OUTPUT_DIR / "image_ocr_results.csv",
    "w",
    newline="",
    encoding="utf-8-sig"
) as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["filename", "ocr_text",
                    "ocr_characters", "status"]
    )
    writer.writeheader()
    writer.writerows(records)

print("\nIMAGE OCR COMPLETED")
print("Processed:", len(records))
print("Metadata saved: dataset/metadata/image_ocr_results.csv")
