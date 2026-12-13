"""Generate and evaluate a synthetic finance corpus in a temporary directory."""

import argparse
import csv
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

import pymupdf

from ingestion_retrieval import Retriever, build


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tesseract", help="Include OCR cases using this Tesseract executable.")
    args = parser.parse_args()
    cases = [
        ("POLICY", "policy.txt", "The central bank reduced its policy repo rate by 25 basis points.",
         "By how many basis points did the central bank cut the repo rate?", None),
        ("EARNINGS", "earnings.pdf", "The manufacturer reported automotive operating profit of 42 million.",
         "What operating profit did the auto manufacturer report?", 2),
        ("MARKET", "market.pdf", "Equity trading volume reached eight million shares.",
         "How many shares changed hands on the equity market?", 1),
    ]
    if args.tesseract:
        cases.extend([
            ("INFLATION", "prices.png", "Consumer price inflation slowed to three percent.",
             "What was the rate of consumer price inflation?", None),
            ("CREDIT", "credit.pdf", "Nonperforming loans fell to two percent on the bank balance sheet.",
             "What percentage of bank loans were nonperforming?", 1),
        ])
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        manifest, store = root / "manifest.csv", root / "index.zip"
        with manifest.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream)
            writer.writerow(["path", "document_id", "use", "verification_status", "scanned_pages"])
            for document_id, name, text, _, page in cases:
                path = root / name
                if path.suffix == ".txt":
                    path.write_text(text, encoding="utf-8")
                else:
                    with pymupdf.open() as pdf:
                        for _ in range((page or 1) - 1):
                            pdf.new_page()
                        pdf.new_page().insert_text((50, 60), text, fontsize=15)
                        if document_id in {"INFLATION", "CREDIT"}:
                            render = pdf[0].get_pixmap(dpi=200)
                            if document_id == "INFLATION":
                                render.save(path)
                            else:
                                with pymupdf.open() as scan:
                                    sheet = scan.new_page()
                                    sheet.insert_image(sheet.rect, pixmap=render)
                                    scan.save(path)
                        else:
                            pdf.save(path)
                writer.writerow([name, document_id, "test", "synthetic", "1" if document_id == "CREDIT" else "none"])
        build(SimpleNamespace(
            root=root, manifest=manifest, store=store, mode="test",
            tesseract=args.tesseract or "tesseract", language="eng",
        ))
        retriever = Retriever(store)
        ranks = []
        for expected, _, _, question, page in cases:
            results = retriever.search(question, k=3)
            rank = next(
                (i for i, result in enumerate(results, 1)
                 if (result["document_id"], result["page_number"]) == (expected, page)), None,
            )
            if rank is not None and expected in {"CREDIT", "INFLATION"}:
                assert results[rank - 1]["extraction_method"] == "ocr"
            ranks.append(rank)
            print(json.dumps({"query": question, "expected": expected, "expected_page": page, "rank": rank}))
        print(json.dumps({
            "hit_at_1": sum(rank == 1 for rank in ranks) / len(ranks),
            "hit_at_3": sum(rank is not None for rank in ranks) / len(ranks),
            "mrr_at_3": sum(1 / rank for rank in ranks if rank) / len(ranks),
        }))
        if None in ranks:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
