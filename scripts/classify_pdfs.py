
import shutil
from pathlib import Path

PROJECT = Path(r"D:\BITS\NLP_Applications\Group125_Finance_RAG")
SOURCE = PROJECT / "dataset" / "pending_review"
LONG = PROJECT / "dataset" / "long_pdfs"
SHORT = PROJECT / "dataset" / "short_pdfs"

LONG.mkdir(parents=True, exist_ok=True)
SHORT.mkdir(parents=True, exist_ok=True)

long_files = [
    "1 Anual Report 2025-2026.pdf",
    "2 Economic Review 2025.pdf",
    "3 NSFI REPORT_English.pdf",
    "4 Annual_Report_FY26_20260828164518.pdf",
    "5 RBI Monetary Policy Report October.pdf",
    "6  NSFE 2020-2025-Version Printable.pdf",
    "7 Q3FY26_Corporate_Earnings_Review_20260305120652.pdf",
    "State of the Economy.pdf",
]

short_files = [
    "Disentangling the Impact of US Monetary Policy on Indian Financial Markets.pdf",
    "Performance of the NBFC Sector during 2025–26.pdf",
    "Shifting Drivers of Imported Inflation.pdf",
]

# Copy, do not delete originals from pending_review
for filename in long_files:
    source_file = SOURCE / filename
    if source_file.exists():
        shutil.copy2(source_file, LONG / filename)
        print("LONG:", filename)
    else:
        print("NOT FOUND:", filename)

for filename in short_files:
    source_file = SOURCE / filename
    if source_file.exists():
        shutil.copy2(source_file, SHORT / filename)
        print("SHORT:", filename)
    else:
        print("NOT FOUND:", filename)

print("\nClassification completed. Original files retained.")
