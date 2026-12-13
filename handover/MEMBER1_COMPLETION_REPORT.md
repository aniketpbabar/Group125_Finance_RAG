# GROUP 125 — MEMBER 1 FINAL COMPLETION AND HANDOVER REPORT

## Project Information

**Project:** Self-Corrective Agentic RAG  
**Domain:** Finance & Investment Research  
**Course:** NLP Applications — Assignment 1 (GS-5)  
**Group:** 125  
**Member:** Member 1  
**Responsibility:** Dataset Collection, Validation, Project Initialization, Dataset Inventory and Literature Review

**Report Type:** Final Administrative Handover  
**Project Status:** Core Member 1 Deliverables Completed; Validation Items Outstanding

---

# 1. Executive Summary

Member 1 completed the primary dataset preparation and research groundwork for the Group 125 Finance & Investment Research project.

The work includes project initialization, dataset collection, PDF inventory, file-integrity checks, PDF text extraction analysis, image inspection, OCR generation, source verification of four topic-based TXT research notes, claim-level content auditing and preparation of the literature review.

The final handover documentation has been prepared.

Certain validation activities remain open, particularly PDF content review and OCR accuracy verification. These limitations are explicitly documented. The dataset must not be considered fully validated or approved for ingestion until the outstanding checks are completed.

---

# 2. Project Directory Structure

The project is maintained in:

`D:\BITS\NLP_Applications\Group125_Finance_RAG`

Major directories:

- dataset/
- dataset/long_pdfs/
- dataset/short_pdfs/
- dataset/images/
- dataset/text_files/
- dataset/metadata/
- dataset/pending_review/
- documentation/
- literature_review/
- scripts/
- handover/

The pending_review directory contains working or duplicate copies. These must not be ingested alongside their classified originals.

---

# 3. Dataset Inventory

## 3.1 Collected Dataset

| Dataset Type | Count |
|---|---:|
| Long PDFs | 8 |
| Short PDFs | 3 |
| Total PDFs | 11 |
| Total PDF pages | 868 |
| PNG images | 4 |
| Topic-based TXT research notes | 4 |
| OCR-generated TXT files | 4 |

## 3.2 PDF Dataset

The collection includes:

- RBI Annual Report 2025–26
- Economic Review 2025
- National Strategy for Financial Inclusion
- NSE Annual Report
- RBI Monetary Policy Report — October 2026
- National Strategy for Financial Education 2020–2025
- Corporate Earnings Review
- Research articles and RBI Bulletin documents

The PDF identity register records document names, page counts, file sizes, available metadata, SHA-256 hashes and duplicate indicators.

---

# 4. PDF Validation and Extraction Analysis

## 4.1 File Integrity and Duplicate Analysis

- SHA-256 file hashes recorded.
- PDF identity and metadata inventory prepared.
- Duplicate detection performed.
- All 11 classified PDF records currently show Duplicate = False.
- Original-source comparison records document 9 byte-identical matches and 2 content-equivalence cases.

The duplicate flag and source-authenticity comparison represent separate checks.

## 4.2 Text Extraction Coverage

| Extraction Status | PDF Count |
|---|---:|
| Full text coverage | 7 |
| Partial text coverage | 4 |
| Total | 11 |

Total pages: 868.

PDF text extraction coverage is a technical extraction result, not proof of factual accuracy.

## 4.3 Problem-Page Review

A total of 27 pages were flagged because no text was extracted.

Visual classification:

| Classification | Pages |
|---|---:|
| Intentionally blank | 18 |
| Scanned text requiring OCR/manual verification | 9 |
| Total classified | 27 |

The classification decisions are recorded in:

`dataset/metadata/pdf_problem_pages_review.csv`

The nine scanned pages remain subject to OCR/manual verification.

## 4.4 PDF Content Review

Full claim-level and factual content review of all 11 PDFs has not been completed.

**Status: PENDING**

---

# 5. Image Dataset and OCR

## 5.1 Image Collection

Four PNG images were collected and registered.

| Image | Topic |
|---|---|
| Image 1 | GDP estimates and growth rates |
| Image 2 | Consumer Price Index inflation |
| Image 3 | RBI Financial Inclusion Index |
| Image 4 | Trends and drivers of CPI inflation |

Image inspection includes image dimensions, format, colour mode, file size and SHA-256 hash.

All four images were visually classified as clear.

## 5.2 OCR Generation

Four OCR text files were generated:

- Image 1_OCR.txt
- Image 2_OCR.txt
- Image 3_OCR.txt
- Image 4_OCR.txt

OCR text generation is complete.

## 5.3 OCR Accuracy Verification

All four OCR outputs were inspected.

| Image | Review Finding | Status |
|---|---|---|
| Image 1 | GDP chart values require final numerical comparison | Pending |
| Image 2 | Legend and plotted values require verification | Pending |
| Image 3 | Decimal and missing-value issues identified | Pending |
| Image 4 | Numerical labels and time-series values fragmented | Pending |

The original OCR files have been preserved.

Image 1's chart structure and GDP growth series were additionally examined against a matching published chart. The fourth growth value was identified as 8.0 rather than 2.0. Exact GDP level observations have not been established from the approximate bar heights.

No unverified numerical corrections should be introduced into the original OCR files.

**Overall OCR accuracy status: 0 of 4 formally verified.**

The verification register is:

`dataset/metadata/ocr_verification_report.csv`

---

# 6. Topic-Based TXT Research Notes

Four research notes were prepared:

1. 01_RBI_Monetary_Policy.txt
2. 02_SEBI_Investor_Protection.txt
3. 03_NSE_Equity_Market.txt
4. 04_Financial_Inclusion.txt

These are concise research summaries, not verbatim copies of official publications.

## 6.1 Source Verification

| Document | Subject | Source Review |
|---|---|---|
| TXT-001 | RBI Monetary Policy | Official RBI source verified |
| TXT-002 | SEBI Investor Protection | Official SEBI sources verified |
| TXT-003 | NSE Equity Market | Official NSE sources verified |
| TXT-004 | Financial Inclusion | Official RBI sources verified |

## 6.2 Claim-Level Content Audit

All four TXT notes passed their claim-level content review.

Important corrections and qualifications were documented, including:

- Repo-rate definition clarification.
- SEBI grievance and online dispute resolution guidance.
- NSE T+1 and optional T+0 settlement descriptions.
- Financial inclusion definition and responsible-credit qualifications.

TXT-004 retains a pending FAME PDF accessibility/relevance check.

The source verification register is:

`dataset/metadata/txt_source_verification.csv`

**TXT ingestion status: NOT YET APPROVED for all four documents.**

Exact source-page mapping for these code-generated research notes has not been established.

---

# 7. Literature Review

A literature review was prepared and saved.

**File:**

`literature_review/Group125_Member1_Literature_Review.docx`

The document covers:

- Retrieval-Augmented Generation
- Finance question-answering challenges
- FinQA and TAT-QA
- Corrective RAG
- Self-RAG
- Agentic RAG
- RAGAS evaluation
- Research gaps and project implications
- References and limitations

The literature review provides the initial research foundation for the project. It is not claimed to be an exhaustive systematic review.

---

# 8. Verification and Metadata Files

The following records have been prepared:

| File | Purpose |
|---|---|
| complete_dataset_inventory.csv | Overall dataset inventory |
| pdf_dataset_inventory.csv | PDF inventory |
| pdf_source_verification.csv | PDF identity, hashes and duplicate flags |
| pdf_detailed_review.csv | PDF metadata and content samples |
| pdf_text_coverage_report.csv | PDF extraction coverage |
| pdf_problem_pages_review.csv | Problem-page visual classifications |
| pdf_first_page_review.csv | First-page inspection |
| pdf_embedded_metadata_report.csv | Embedded PDF metadata |
| image_inspection.csv | Image technical inspection |
| image_metadata.csv | Image metadata |
| image_ocr_results.csv | OCR generation results |
| ocr_verification_report.csv | OCR accuracy review status |
| txt_source_verification.csv | TXT source and content verification |
| dataset_validation_summary.txt | Dataset validation summary |

---

# 9. Outstanding Validation Items

The following activities must be completed before final dataset approval:

1. Complete factual content review of all 11 PDFs.
2. Complete OCR accuracy verification for all four images.
3. Verify OCR/manual transcription of the nine scanned PDF pages.
4. Confirm the FAME PDF accessibility and relevance for TXT-004.
5. Reconcile all final metadata and validation records.
6. Approve only documents that satisfy the project's source and content validation requirements.

---

# 10. Dataset Ingestion Restrictions

Until outstanding validation is complete:

- Do not treat unverified OCR text as authoritative.
- Do not infer missing numerical chart values.
- Preserve original OCR outputs.
- Do not ingest duplicate working copies from pending_review.
- Do not treat text extraction coverage as factual content verification.
- Do not mark all PDFs as content-reviewed without evidence.
- Keep unapproved documents excluded from the approved ingestion set.
- Maintain separate records for source authenticity, content accuracy and ingestion approval.

---

# 11. Member 1 Responsibility Assessment

| Member 1 Responsibility | Assessment |
|---|---|
| Dataset collection | Completed |
| Project initialization | Completed |
| Dataset inventory | Completed |
| PDF identity and duplicate analysis | Completed |
| PDF text extraction analysis | Completed |
| PDF problem-page visual classification | Completed |
| Image collection and inspection | Completed |
| OCR generation | Completed |
| OCR accuracy verification | Pending |
| TXT source identification | Completed |
| TXT claim-level content audit | Completed |
| Literature review preparation | Completed |
| Final handover documentation | Completed |
| Full PDF content review | Pending |
| Final dataset ingestion approval | Pending |

---

# 12. Final Handover Decision

Member 1 has completed the core dataset collection, initialization, inventory, research-note verification and literature-review responsibilities.

The administrative handover is prepared and documented.

The remaining PDF content review, OCR accuracy verification and final ingestion approval are explicitly carried forward as open validation activities.

**Member 1 Administrative Handover: COMPLETED**

**Dataset Validation: PARTIALLY COMPLETED**

**Overall Dataset Approval: PENDING**

**Dataset Ingestion Approval: NOT YET GRANTED**

---

# 13. Final Project Handover Location

Project root:

`D:\BITS\NLP_Applications\Group125_Finance_RAG`

Final report:

`handover/MEMBER1_COMPLETION_REPORT.md`

Literature review:

`literature_review/Group125_Member1_Literature_Review.docx`

End of Member 1 Final Completion and Handover Report.
