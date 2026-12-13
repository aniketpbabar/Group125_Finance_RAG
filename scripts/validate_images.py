
from pathlib import Path
from PIL import Image
import hashlib

BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_DIR = BASE_DIR / "dataset" / "images"

SUPPORTED = {".png", ".jpg", ".jpeg", ".webp"}

print("=" * 65)
print("GROUP 125 - IMAGE VALIDATION REPORT")
print("=" * 65)

if not IMAGE_DIR.exists():
    print("ERROR: Images folder does not exist!")
    raise SystemExit(1)

files = [
    f for f in IMAGE_DIR.iterdir()
    if f.is_file() and f.suffix.lower() in SUPPORTED
]

print(f"\nTotal image files: {len(files)}")

valid = 0
invalid = 0
hashes = {}

for index, file in enumerate(files, 1):
    print(f"\n{index}. {file.name}")

    try:
        # Verify image integrity
        with Image.open(file) as img:
            img.verify()

        # Reopen to inspect properties
        with Image.open(file) as img:
            width, height = img.size
            image_format = img.format
            mode = img.mode

        # Duplicate detection
        digest = hashlib.sha256(file.read_bytes()).hexdigest()
        duplicate = digest in hashes

        if duplicate:
            print(f"   DUPLICATE: {hashes[digest]}")
        else:
            hashes[digest] = file.name

        print(f"   Format: {image_format}")
        print(f"   Dimensions: {width} x {height}")
        print(f"   Color mode: {mode}")
        print(f"   Size: {file.stat().st_size / 1024:.2f} KB")
        print("   Integrity: PASS")

        if width < 100 or height < 100:
            print("   WARNING: Image resolution is very low")

        valid += 1

    except Exception as e:
        print(f"   Integrity: FAIL - {e}")
        invalid += 1

print("\n" + "=" * 65)
print("FINAL VALIDATION SUMMARY")
print("=" * 65)
print(f"Total images : {len(files)}")
print(f"Valid images : {valid}")
print(f"Invalid      : {invalid}")
print(f"Unique images: {len(hashes)}")

if invalid == 0 and len(files) > 0:
    print("\nRESULT: IMAGE FILE VALIDATION PASSED")
else:
    print("\nRESULT: CHECK REQUIRED")

print("=" * 65)
