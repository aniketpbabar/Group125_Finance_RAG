
from pathlib import Path
from pypdf import PdfReader
import hashlib

PROJECT = Path(__file__).resolve().parents[1]

files = {
    "LOCAL": PROJECT / "dataset" / "long_pdfs"
            / "2 Economic Review 2025.pdf",

    "OFFICIAL": PROJECT / "verification"
               / "02ECONOMIC290526A740C58028714AF48C37BEFC380C3BBE.pdf"
}

def normalize(text):
    return " ".join((text or "").split())

print("PDF-002 DOCUMENT COMPARISON")
print("===========================")

readers = {}

for label, path in files.items():
    if not path.exists():
        raise FileNotFoundError(path)

    reader = PdfReader(str(path))
    readers[label] = reader

    print(f"\n{label}")
    print("Filename:", path.name)
    print("Size (KB):", round(path.stat().st_size / 1024, 2))
    print("Pages:", len(reader.pages))
    print("Metadata:", reader.metadata)

    first_text = normalize(reader.pages[0].extract_text())
    print("First page preview:", first_text[:500])

local = readers["LOCAL"]
official = readers["OFFICIAL"]

matching_pages = 0
total = min(len(local.pages), len(official.pages))

for i in range(total):
    local_text = normalize(local.pages[i].extract_text())
    official_text = normalize(official.pages[i].extract_text())

    if local_text == official_text:
        matching_pages += 1

print("\nCONTENT COMPARISON")
print("==================")
print("Local pages:", len(local.pages))
print("Official pages:", len(official.pages))
print("Pages compared:", total)
print("Pages with identical extracted text:", matching_pages)
print("Pages with different extracted text:", total - matching_pages)

print("\nNOTE:")
print("Matching extracted text does not prove identical layout,")
print("images, tables, or complete document authenticity.")
