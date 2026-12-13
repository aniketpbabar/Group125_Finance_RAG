
from pathlib import Path
from pypdf import PdfReader

PROJECT = Path(__file__).resolve().parents[1]

official = PROJECT / "verification" / "NSFE202020251BD2A32E39F74D328239740D4C93980D.pdf"
dataset = PROJECT / "dataset" / "long_pdfs" / "6  NSFE 2020-2025-Version Printable.pdf"

official_reader = PdfReader(str(official))
dataset_reader = PdfReader(str(dataset))

checks = [
    ("Official PDF", official_reader, [27, 51]),
    ("Dataset PDF", dataset_reader, [24, 31]),
]

for label, reader, pages in checks:
    print("\n" + "=" * 65)
    print(label)
    print("=" * 65)

    for page_number in pages:
        page = reader.pages[page_number - 1]
        text = page.extract_text() or ""

        print(f"\n--- PAGE {page_number} ---")
        print("Extracted characters:", len(text))
        print(text[:2500] if text.strip() else
              "[NO EXTRACTABLE TEXT - VISUAL INSPECTION REQUIRED]")
