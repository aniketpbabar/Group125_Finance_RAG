
import fitz
import pandas as pd
from pathlib import Path

PROJECT = Path(r"D:\BITS\NLP_Applications\Group125_Finance_RAG")
SOURCE = PROJECT / "dataset" / "pending_review"
OUTPUT = PROJECT / "dataset" / "metadata"

OUTPUT.mkdir(parents=True, exist_ok=True)

records = []

for file in SOURCE.glob("*.pdf"):

    try:
        doc = fitz.open(file)

        first_page = doc[0].get_text("text") if len(doc) else ""

        sample_pages = []
        for i in range(min(3, len(doc))):
            sample_pages.append(doc[i].get_text("text")[:1200])

        metadata = doc.metadata

        records.append({
            "File Name": file.name,
            "Page Count": len(doc),
            "Size MB": round(file.stat().st_size / (1024*1024), 2),
            "PDF Title": metadata.get("title", ""),
            "PDF Author": metadata.get("author", ""),
            "First Page Text": first_page[:2000],
            "Content Samples": "\n\n".join(sample_pages)
        })

        print(f"Analyzed: {file.name} ({len(doc)} pages)")
        doc.close()

    except Exception as e:
        print(f"Failed: {file.name}: {e}")

if records:
    df = pd.DataFrame(records)

    path = OUTPUT / "pdf_detailed_review.csv"
    df.to_csv(path, index=False, encoding="utf-8-sig")

    print("\nDetailed review generated:", path)
    print("Total PDFs analyzed:", len(records))
