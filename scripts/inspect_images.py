
from pathlib import Path
from PIL import Image, ImageDraw
import csv

BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_DIR = BASE_DIR / "dataset" / "images"
OUTPUT_DIR = BASE_DIR / "dataset" / "metadata"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

files = sorted([
    f for f in IMAGE_DIR.iterdir()
    if f.suffix.lower() in [".png", ".jpg", ".jpeg", ".webp"]
])

# Create contact sheet
thumb_width = 400
thumb_height = 300
label_height = 40

sheet = Image.new(
    "RGB",
    (thumb_width * 2, (thumb_height + label_height) * 2),
    "white"
)

draw = ImageDraw.Draw(sheet)
records = []

for index, file in enumerate(files):
    with Image.open(file) as img:
        img = img.convert("RGB")
        original_size = img.size

        img.thumbnail((thumb_width - 20, thumb_height - 20))

        x = (index % 2) * thumb_width
        y = (index // 2) * (thumb_height + label_height)

        sheet.paste(img, (x + 10, y + 10))

        draw.text(
            (x + 10, y + thumb_height + 5),
            file.name,
            fill="black"
        )

        records.append({
            "image_name": file.name,
            "width": original_size[0],
            "height": original_size[1],
            "format": file.suffix.lower(),
            "file_size_kb": round(file.stat().st_size / 1024, 2),
            "ocr_text": "",
            "description": "Pending visual review",
            "rag_status": "Pending"
        })

sheet.save(OUTPUT_DIR / "image_contact_sheet.jpg")

# Save metadata
csv_path = OUTPUT_DIR / "image_metadata.csv"

with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

print("IMAGE INSPECTION COMPLETED")
print("Images found:", len(files))
print("Contact sheet:", OUTPUT_DIR / "image_contact_sheet.jpg")
print("Metadata CSV:", csv_path)
