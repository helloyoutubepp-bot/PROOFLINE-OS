# EP-002 — Gemini Research Package Audit

**Audit date:** 2026-12-04  
**Package received:** Gemini retrieval-status notes (7 Markdown files) and `master_document_index.csv`  
**Audit status:** RETRIEVAL MANIFEST REVIEWED; ORIGINAL DOCUMENT ARCHIVE NOT RECEIVED  
**Episode status:** RESERVE — NOT GREENLIT

## 1. Scope and limits

The user supplied seven retrieval-status Markdown files and a CSV index. The ZIP archive / underlying source-document bundle described by Gemini was not included. The CSV is a retrieval manifest, not a substitute for the PDFs, docket attachments, exhibits, or transcripts it lists.

This audit:
- reviews the supplied retrieval statuses and index;
- checks accessible source documents for selected procedural points;
- distinguishes Gemini-reported retrieval from files directly present in this conversation;
- does not certify that every source listed as retrieved was independently downloaded and hashed in this intake.

## 2. Retrieval inventory

The CSV contains **35 rows**, with these statuses:

| Retrieval status | Rows |
|---|---:|
| RETRIEVED AND INSPECTED | 8 |
| RETRIEVED — PARTIAL | 1 |
| LOCATED — NOT ACCESSIBLE | 24 |
| NOT LOCATED | 2 |
| **Total** | **35** |

The source-index README says “29 tracked primary/secondary records.” That count does not match the 35 CSV rows. The difference may reflect a different counting convention for parent docket entries versus attachments/exhibits, but the manifest does not define it. Keep the exact CSV count (35 rows) and flag the README count for clarification; do not describe the index as 29 rows.

### Reported retrieved and inspected (8 rows)
- DOJ SDNY press release, Sept. 16, 2013.
- DOJ SDNY press release, Apr. 21, 2014.
- De Sole Dkt. 117 (2013).
- De Sole Dkt. 262 (2015).
- Hilti Dkt. 253 (2019).
- De Sole Dkt. 443 (2016).
- De Sole Dkt. 471 (2016).
- De Sole Dkt. 473 (2016).

These are statuses reported by Gemini in the supplied index. In this intake, the full binary files were not uploaded. Independently accessible text/PDF copies of Dkts. 262, 443 and 473 were checked through their listed public mirrors; Dkt. 473's three-page PDF was opened and inspected in the browser. Dkt. 471 has a direct CourtListener RECAP PDF URL in the supplied index, which resolves the earlier URL/provenance ambiguity in Gemini's report, but its PDF binary was not attached here and the attempted direct browser open returned an internal retrieval error. The RECAP link and reported status should be preserved; the PDF itself still needs to be included in the project archive and hashed.

### Reported partial retrieval (1 row)
- De Sole Dkt. 260 — only snippets / footnote 1, per the CSV.

### Located but not accessible (24 rows)
- Rosales criminal case Dkts. 23, 26, 33, 43, 59, 61, 62 and 67.
- De Sole Dkts. 118, 157 and 164.
- De Sole Dkt. 177 plus Exhibits B–I (nine CSV rows).
- De Sole Dkt. 236, Ex. 292 (Orion draft report).
- De Sole trial transcripts Dkts. 400–442.
- De Sole Dkt. 236 deposition exhibits 5, 8 and 15.
- Howard case Dkts. 224, 228 and dismissal material.

These entries are located by docket text or index reference but their source PDFs/exhibits are PACER-gated or otherwise not supplied. A court opinion quoting an exhibit is not the same as direct inspection of the exhibit.

### Not located (2 rows)
- Jan. 25, 2009 Carmean-to-Martin fax (exact docket/exhibit number not verified).
- Orion lab notes / final or revised report.

## 3. Important procedural clarification — Michael Hammer

The earlier audit characterized Hammer's summary-judgment disposition and later settlement as a material unresolved contradiction. That characterization was too strong and is corrected here.

The accessible October 9, 2015 Doc. 262 says Hammer was entitled to summary judgment on the substantive RICO and RICO-conspiracy claims, aiding-and-abetting-fraud claims, and fraud-conspiracy claims. It also describes the court's grant of summary judgment to Hammer and Andrade as to all claims then before it.

The supplied index identifies De Sole Dkt. 443 as a two-page “Order and Joint Stipulation of Dismissal.” The accessible full text says that plaintiffs and Knoedler, 8-31 Holdings, and Michael Hammer had agreed to settle under a Feb. 9, 2016 settlement agreement provided to the court in camera, and that **all claims against Knoedler, 8-31, and Hammer were voluntarily dismissed with prejudice**. The settlement terms are confidential. Doc. 471 subsequently describes the claims against Hammer among those settled. Doc. 473 confirms that only Rosales and Jose Carlos Bergantinos Diaz remained for the damages inquest.

**Correct narration of procedural sequence:** The court granted Hammer summary judgment on the specified claims in the October 2015 summary-judgment ruling; in February 2016, the De Sole action's claims against Hammer (as well as Knoedler and 8-31) were also dismissed with prejudice pursuant to a confidential settlement. Do not imply that the settlement was an admission, and do not erase the earlier summary-judgment rulings. The exact relationship between the summary-judgment disposition and settlement should be described as procedural sequence, not as evidence of culpability.

Sources:
- Doc. 262: https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1%3A2012cv02313/394017/262/
- Doc. 443 mirror: https://www.scribd.com/doc/298903882/Court-Order-in-Settlement-of-Rothko-Case-vs-Knoedler-Hammer
- Doc. 473: https://cases.justia.com/federal/district-courts/new-york/nysdce/1:2012cv02313/394017/473/0.pdf

## 4. Other substantive cautions

### A. Dkt. 473 and the separate judgment instrument
Dkt. 473 is an **ORDER** adopting the R&R and directing the Clerk to enter judgment against Rosales and Carlos Bergantinos Diaz for $24.9 million plus prejudgment interest on $8.3 million at 9% per annum from Dec. 17, 2004 to entry of judgment. It is not itself labeled a separate judgment instrument. The CSV does not list the separate judgment entry. Until that entry is retrieved, describe Dkt. 473 as the adopting order and directive to enter judgment. Do not say the amount was collected or paid.

### B. Provenance chronology must not convert allegations into facts
The chronology states as fact that Jose Carlos Bergantinos Diaz recruited Pei-Shen Qian and that Qian painted 60+ works for payments from Rosales and the brothers. The supplied package's actor matrix correctly treats the 2014 criminal charges as indictment allegations. Use attributed language such as “the 2014 indictment alleged…” unless a final adjudication or other directly inspected primary evidence supports a stronger statement.

The chronology also says Rosales “switches advisor to David Herbert (d. 1995)” in 2003. That wording is misleading because Herbert was deceased by then. Describe only a claimed provenance/ownership route involving Herbert, attributed to the relevant representation and dated source.

### C. “Primary-source grounded” overstates the provenance chronology
Docs. 262 and 471 are judicial records, but many passages summarize party submissions, deposition testimony, pleadings, or evidence viewed under procedural standards. Each chronology entry needs a source-type label:
- guilty-plea admission;
- criminal indictment allegation;
- civil complaint allegation deemed admitted against a defaulting defendant;
- undisputed Rule 56.1 fact / admission;
- contested summary-judgment evidence or inference;
- expert report/testimony;
- secondary reporting;
- unknown.

### D. Criminal transcript entries 59, 61 and 62
The CSV describes Dkt. 62 as a notice of filing of an official transcript for a Jan. 3, 2017 proceeding, while other entries relate to the Jan. 31, 2017 sentencing. Do not bundle Dkts. 59, 61 and 62 as one transcript. Obtain each docket entry and PDF and reconcile proceeding date, filing date, and transcript coverage.

### E. Orion report and Carmean fax
The CSV confirms Dkt. 236 Ex. 292 is PACER-gated and the fax is not located. The forensic account remains a judicial-opinion summary of the cited draft report plus secondary reporting of James Martin's trial testimony. Do not describe the fax as directly inspected or assert that it proves intentional alteration. The complete Orion report, lab notes/data, fax, and relevant testimony remain outstanding.

### F. Money obligations
Keep the criminal $33.2 million forfeiture and $81 million restitution order separate from the De Sole civil $24.9 million RICO judgment plus prejudgment interest. The supplied manifest does not establish collection or payment of any of these amounts. The victim schedule and forfeiture property schedule are PACER-gated.

## 5. Evidence-status decisions after this intake

| Material | Status |
|---|---|
| Seven retrieval-status Markdown files | RECEIVED AND REVIEWED |
| `master_document_index.csv` | RECEIVED AND REVIEWED (35 rows) |
| Full Gemini ZIP / original source bundle | NOT RECEIVED |
| Rosales Dkts. 23, 26, 33, 43, 59, 61, 62, 67 | LOCATED — NOT ACCESSIBLE per Gemini index |
| De Sole Dkt. 177 and Exhibits B–I | LOCATED — NOT ACCESSIBLE per Gemini index |
| Orion Dkt. 236 Ex. 292 | LOCATED — NOT ACCESSIBLE per Gemini index |
| Jan. 25, 2009 Carmean fax | NOT LOCATED |
| Trial transcripts Dkts. 400–442 | LOCATED — NOT ACCESSIBLE per Gemini index |
| Doc. 262 | Gemini reports retrieved/inspected; public text independently opened here |
| Doc. 443 | Gemini reports retrieved/inspected; full two-page mirror text inspected here |
| Doc. 471 | Gemini reports retrieved/inspected; direct RECAP PDF URL supplied; binary not attached and direct browser retrieval failed in this intake |
| Doc. 473 | Gemini reports retrieved/inspected; three-page PDF independently opened here |
| Separate judgment entry following Doc. 473 | NOT LISTED / NOT VERIFIED |

## 6. Research gate reassessment

**Retrieval mapping:** IMPROVED. The 35-row index gives a useful document-by-document retrieval map, including exact PACER blockers and direct public links for key court opinions.

**Primary-source completeness:** NOT PASSED. The key criminal docket PDFs, Crowell Declaration/exhibits, Orion report, trial transcripts and lab records remain unavailable in the supplied files.

**Claim corroboration:** NOT PASSED. Multiple central claims still lack two genuinely independent sources; multiple reports of the same testimony are not independent primary corroboration.

**Procedural/legal posture:** IMPROVED, PARTIAL. The Hammer sequence is now reconcilable at a high level; the separate judgment entry after Doc. 473 and other primary records remain to be checked.

**Forensic evidence:** NOT PASSED. Orion Ex. 292, lab records, fax and complete expert testimony are not in hand.

**Rights clearance:** NOT PASSED. The supplied package contains no asset-specific licenses, permissions, public-domain determinations, or fair-use analyses. Credits do not substitute for a defensible legal basis.

**EP-002 decision:** REMAINS RESERVE — NOT GREENLIT. No scriptwriting, storyboard, production, PR, release, or merge to `main` is authorized by this intake.

## 7. Required next intake

1. Upload Gemini's actual ZIP archive / source-document bundle if available. The seven README files and CSV are not the source PDFs.
2. Prioritize the accessible full PDFs for Docs. 117, 262, 443, 471 and 473, plus Hilti Doc. 253, into the episode's evidence archive; preserve exact source URLs and compute SHA-256 locally.
3. Obtain Rosales criminal Docs. 23, 26, 33, 43, 59, 61, 62 and 67, including restitution and forfeiture schedules.
4. Obtain De Sole Dkt. 177 with Exhibits B–I, Dkt. 236 Ex. 292, the separate judgment entry after Doc. 473, and relevant trial/deposition transcripts.
5. Reconcile the CSV's 35 data rows with the README's “29 tracked records” count and define the counting convention.
6. Keep the Jan. 25, 2009 fax and Orion lab notes/final report marked NOT LOCATED until the exact documents are obtained.
7. Verify docket number, filing date, pagination, completeness, and SHA-256 for each original file before promoting it to directly inspected evidence.
8. Reassess the claim matrix and episode hard gates only after the primary documents and asset-rights records are inspected.

---
**Audit conclusion:** The new files materially improve the retrieval map and resolve the earlier Hammer-status concern at the procedural-sequence level. They do not contain the full source-document archive. EP-002 remains RESERVE — NOT GREENLIT.
