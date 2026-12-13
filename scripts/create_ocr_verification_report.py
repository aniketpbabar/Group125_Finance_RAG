
from pathlib import Path
import csv

PROJECT = Path(__file__).resolve().parents[1]
OCR_DIR = PROJECT / "dataset" / "text_files"
IMAGE_DIR = PROJECT / "dataset" / "images"
OUTPUT_DIR = PROJECT / "dataset" / "metadata"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

image_topics = {
    "Image 1": "GDP estimates and growth rates",
    "Image 2": "Consumer Price Index inflation",
    "Image 3": "RBI financial inclusion index",
    "Image 4": "Trends and drivers of CPI inflation"
}

rows = []

for image_name, topic in image_topics.items():

    ocr_file = OCR_DIR / f"{image_name}_OCR.txt"
    image_file = IMAGE_DIR / f"{image_name}.png"

    if ocr_file.exists():
        text = ocr_file.read_text(
            encoding="utf-8",
            errors="replace"
        )
        ocr_status = "OCR TEXT AVAILABLE"
    else:
        text = ""
        ocr_status = "OCR FILE MISSING"

    image_status = (
        "IMAGE AVAILABLE - MANUAL REVIEW REQUIRED"
        if image_file.exists()
        else "IMAGE FILE NOT FOUND"
    )

    rows.append({
        "image_file": image_file.name,
        "topic": topic,
        "ocr_file": ocr_file.name,
        "ocr_characters": len(text),
        "ocr_status": ocr_status,
        "image_status": image_status,
        "content_accuracy": "NOT YET VERIFIED",
        "review_notes": ""
    })

report = OUTPUT_DIR / "ocr_verification_report.csv"

with report.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=rows[0].keys()
    )
    writer.writeheader()
    writer.writerows(rows)

print("OCR verification report created:")
print(report)

for row in rows:
    print(
        row["image_file"],
        "|",
        row["ocr_status"],
        "|",
        row["image_status"]
    )
