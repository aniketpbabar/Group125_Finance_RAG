
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
TXT_DIR = PROJECT / "dataset" / "text_files"

print("\nTXT DATASET VALIDATION")
print("=" * 55)

txt_files = sorted(TXT_DIR.glob("*.txt"))

summary_count = 0
ocr_count = 0

for file in txt_files:
    content = file.read_text(
        encoding="utf-8",
        errors="replace"
    ).strip()

    is_ocr = "_OCR" in file.stem.upper()

    if is_ocr:
        ocr_count += 1
        status = "MANUAL REVIEW REQUIRED"
    else:
        summary_count += 1
        status = (
            "BASIC CHECK PASS"
            if len(content) >= 100
            else "REVIEW REQUIRED"
        )

    print(f"\nFile: {file.name}")
    print(f"Characters: {len(content)}")
    print(f"Words: {len(content.split())}")
    print(f"Status: {status}")
    print(f"Preview: {content[:200]}")

print("\n" + "=" * 55)
print(f"Total TXT files: {len(txt_files)}")
print(f"Research notes: {summary_count}")
print(f"OCR files: {ocr_count}")
print("Validation completed.")
