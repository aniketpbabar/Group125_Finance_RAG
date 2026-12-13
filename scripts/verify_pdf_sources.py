
import fitz
import hashlib
import pandas as pd
from pathlib import Path

PROJECT = Path(r"D:\BITS\NLP_Applications\Group125_Finance_RAG")
SOURCE = PROJECT / "dataset" / "pending_review"
OUTPUT = PROJECT / "dataset" / "metadata"

OUTPUT.mkdir(parents=True, exist_ok=True)

records = []

for pdf in sorted(SOURCE.glob("*.pdf")):
    try:
        doc = fitz.open(pdf)
        metadata = doc.metadata

        first_text = doc[0].get_text("text")[:2500] if len(doc) else ""

        sha256 = hashlib.sha256(pdf.read_bytes()).hexdigest()

        records.append({
            "File Name": pdf.name,
            "Pages": len(doc),
            "Size MB": round(pdf.stat().st_size / 1048576, 2),
            "PDF Title": metadata.get("title", ""),
            "PDF Author": metadata.get("author", ""),
            "First Page Text": first_text,
            "SHA256": sha256,
        })

        print(f"Verified metadata: {pdf.name}")
        doc.close()

    except Exception as e:
        print(f"ERROR: {pdf.name}: {e}")

df = pd.DataFrame(records)

if not df.empty:
    df["Duplicate"] = df["SHA256"].duplicated(keep=False)

    output = OUTPUT / "pdf_source_verification.csv"
    df.to_csv(output, index=False, encoding="utf-8-sig")

    print("\nVerification report generated:")
    print(output)
    print("\nTotal PDFs:", len(df))
    print("Possible duplicate files:", df["Duplicate"].sum())
