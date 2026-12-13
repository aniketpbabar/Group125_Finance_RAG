
import csv
from pathlib import Path

csv_path = Path("dataset/metadata/txt_source_verification.csv")

updates = {
    "TXT-001": {
        "verification_date": "11 December 2026",
        "source_mapping_status": "OFFICIAL SOURCE VERIFIED",
        "content_accuracy_status": "KEY CLAIMS VERIFIED; FULL CLAIM-LEVEL AUDIT PENDING",
        "verified_claims": (
            "RBI monetary policy responsibility; price stability with growth; "
            "CPI inflation target of 4% with 2%-6% tolerance band for "
            "April 2026-March 2031; six-member MPC; policy repo rate; "
            "WACR alignment through liquidity management."
        ),
        "evidence_sources": (
            "https://www.rbi.org.in/scripts/FS_Overview.aspx?fn=2752"
        ),
        "pending_checks": (
            "Verify repo-rate definition and transmission details against "
            "specific RBI explanatory publications. Complete sentence-level audit."
        ),
    },
    "TXT-002": {
        "verification_date": "11 December 2026",
        "source_mapping_status": "OFFICIAL SOURCE VERIFIED",
        "content_accuracy_status": "KEY CLAIMS VERIFIED; FULL CLAIM-LEVEL AUDIT PENDING",
        "verified_claims": (
            "Investor rights to fair treatment, time-bound grievance redressal "
            "through SCORES, quality services and access to ODR for eligible disputes."
        ),
        "evidence_sources": (
            "https://investor.sebi.gov.in/Investor-charter.html | "
            "https://scores.gov.in/"
        ),
        "pending_checks": (
            "Verify exact grievance timelines, eligible categories and current "
            "ODR procedure. Complete sentence-level audit."
        ),
    },
    "TXT-003": {
        "verification_date": "11 December 2026",
        "source_mapping_status": "OFFICIAL SOURCES VERIFIED",
        "content_accuracy_status": "KEY CLAIMS VERIFIED; SETTLEMENT QUALIFICATION REQUIRED",
        "primary_source_url": (
            "https://betanseapi.nseindia.com/static/products-services/equity-market-trading-system"
        ),
        "additional_source_url": (
            "https://betanseapi.nseindia.com/static/products-services/equity-market-segment"
            " | https://betanseapi.nseindia.com/static/products-services/t0-settlement-cycle"
        ),
        "verified_claims": (
            "Automated order-driven trading and price-time priority are supported "
            "by NSE trading-system material."
        ),
        "evidence_sources": (
            "https://betanseapi.nseindia.com/static/products-services/equity-market-trading-system | "
            "https://betanseapi.nseindia.com/static/products-services/equity-market-segment | "
            "https://betanseapi.nseindia.com/static/products-services/t0-settlement-cycle"
        ),
        "pending_checks": (
            "Confirm current T+1 applicability and optional T+0 eligibility. "
            "Review participant descriptions and complete sentence-level audit."
        ),
    },
    "TXT-004": {
        "verification_date": "11 December 2026",
        "source_mapping_status": "OFFICIAL SOURCES VERIFIED",
        "content_accuracy_status": "KEY CLAIMS VERIFIED; FULL CLAIM-LEVEL AUDIT PENDING",
        "verified_claims": (
            "NSFI 2025-30 title, release date of 1 December 2025, "
            "five strategic objectives and 47 action points are supported by RBI."
        ),
        "evidence_sources": (
            "https://www.rbi.org.in/Scripts/PublicationReportDetails.aspx?ID=1307&UrlPage= | "
            "https://www.rbi.org.in/Scripts/FS_Overview.aspx?fn=2754"
        ),
        "pending_checks": (
            "Map individual claims about insurance, pensions, digital payments "
            "and responsible borrowing to specific source sections. "
            "Complete sentence-level audit."
        ),
    },
}

with csv_path.open("r", newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    original_fields = reader.fieldnames or []

new_fields = [
    "verification_date",
    "verified_claims",
    "evidence_sources",
    "pending_checks",
]

fields = list(dict.fromkeys(original_fields + new_fields))

for row in rows:
    doc_id = row.get("document_id", "")
    if doc_id in updates:
        for key, value in updates[doc_id].items():
            row[key] = value

    # No document is approved for ingestion at this stage.
    row["ingestion_status"] = "NOT YET APPROVED"

with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("TXT SOURCE VERIFICATION CSV UPDATED")
print("Records:", len(rows))
print("Output:", csv_path.resolve())
print("Ingestion approval: NOT YET APPROVED")
