
import fitz
from pathlib import Path

PROJECT = Path(r"D:\BITS\NLP_Applications\Group125_Finance_RAG")
SOURCE = PROJECT / "dataset" / "pending_review"
OUTPUT = PROJECT / "dataset" / "metadata" / "cover_previews"
OUTPUT.mkdir(parents=True, exist_ok=True)

files = [
    "1 Anual Report 2025-2026.pdf",
    "3 NSFI REPORT_English.pdf",
    "4 Annual_Report_FY26_20260828164518.pdf",
]

for filename in files:
    path = SOURCE / filename

    if not path.exists():
        print(f"NOT FOUND: {filename}")
        continue

    doc = fitz.open(path)
    print(f"\n--- {filename} ---")
    print("Pages:", len(doc))

    # Extract text from the first two pages
    for page_no in range(min(2, len(doc))):
        print(f"\nPage {page_no + 1}:")
        print(doc[page_no].get_text("text")[:1800] or
              "[No selectable text; inspect the page image]")

    # Save first-page preview
    if len(doc):
        pix = doc[0].get_pixmap(matrix=fitz.Matrix(1.5, 1.5))
        output_file = OUTPUT / f"{path.stem}_cover.png"
        pix.save(output_file)
        print("\nCover image saved:", output_file)

    doc.close()
