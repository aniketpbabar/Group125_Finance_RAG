
from pathlib import Path
from pypdf import PdfReader
import re
import hashlib

PROJECT = Path(__file__).resolve().parents[1]

official = PROJECT / "verification" / "NSFIREPORT100119FF91DAA6B73B497A923CC11E0811776D.pdf"
dataset = PROJECT / "dataset" / "long_pdfs" / "3 NSFI REPORT_English.pdf"


def normalize(text):
    return re.sub(r"\s+", " ", text or "").strip()


def inspect(path):
    reader = PdfReader(str(path))
    pages = [normalize(page.extract_text() or "") for page in reader.pages]
    return pages


official_pages = inspect(official)
dataset_pages = inspect(dataset)

print("PDF-003 CONTENT COMPARISON")
print("==========================")
print("Official pages:", len(official_pages))
print("Dataset pages:", len(dataset_pages))

if len(official_pages) != len(dataset_pages):
    print("PAGE COUNT: DIFFERENT")
else:
    print("PAGE COUNT: MATCH")

if len(official_pages) == len(dataset_pages):
    differences = []
    for i, (a, b) in enumerate(zip(official_pages, dataset_pages), start=1):
        if a != b:
            differences.append(i)

    print("Pages with different extracted text:", differences)
    print("Identical extracted text:",
          "YES" if not differences else "NO")
else:
    print("Text comparison skipped because page counts differ.")

print("Official pages with no extracted text:",
      [i + 1 for i, p in enumerate(official_pages) if not p])
print("Dataset pages with no extracted text:",
      [i + 1 for i, p in enumerate(dataset_pages) if not p])
