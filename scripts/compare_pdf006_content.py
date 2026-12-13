
from pathlib import Path
from pypdf import PdfReader
from difflib import SequenceMatcher
import re

PROJECT = Path(__file__).resolve().parents[1]

official = PROJECT / "verification" / "NSFE202020251BD2A32E39F74D328239740D4C93980D.pdf"
dataset = PROJECT / "dataset" / "long_pdfs" / "6  NSFE 2020-2025-Version Printable.pdf"


def normalize(text):
    text = (text or "").lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_document(path):
    reader = PdfReader(str(path))
    pages = [
        normalize(page.extract_text() or "")
        for page in reader.pages
    ]
    return pages


official_pages = extract_document(official)
dataset_pages = extract_document(dataset)

official_text = " ".join(p for p in official_pages if p)
dataset_text = " ".join(p for p in dataset_pages if p)

matcher = SequenceMatcher(
    None,
    official_text,
    dataset_text,
    autojunk=False
)

print("PDF-006 COMPLETE DOCUMENT COMPARISON")
print("====================================")
print("Official page count:", len(official_pages))
print("Dataset page count:", len(dataset_pages))

print("\nOfficial extracted characters:", len(official_text))
print("Dataset extracted characters:", len(dataset_text))

print("\nOverall text similarity:",
      round(matcher.ratio() * 100, 2), "%")

print("\nExact complete extracted-text match:",
      "YES" if official_text == dataset_text else "NO")

print("\nOfficial pages without extracted text:",
      [i + 1 for i, p in enumerate(official_pages) if not p])

print("Dataset pages without extracted text:",
      [i + 1 for i, p in enumerate(dataset_pages) if not p])

# Best page-level matches for pages not matched exactly.
print("\nBEST PAGE-LEVEL MATCHES")
print("=======================")

for label, source_pages, target_pages in [
    ("Official", official_pages, dataset_pages),
    ("Dataset", dataset_pages, official_pages)
]:
    print(f"\n{label} pages:")

    for i, page in enumerate(source_pages):
        if not page:
            continue

        scores = [
            SequenceMatcher(None, page, other, autojunk=False).ratio()
            if other else 0
            for other in target_pages
        ]

        best_index = max(range(len(scores)), key=scores.__getitem__)
        best_score = scores[best_index] * 100

        if best_score < 100:
            print(
                f"{label} page {i + 1}: "
                f"best match page {best_index + 1}, "
                f"similarity {best_score:.1f}%"
            )
