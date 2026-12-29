# Love Money AI GPTs — Drive dataset

This dataset indexes all 29 sources in the supplied Google Drive folder. `manifest.json` records source IDs, original titles, categories, SHA-256 of the downloaded file, extraction status, and paths. `records/` contains UTF-8 JSON Lines files derived from source PDF pages, Word paragraphs, and spreadsheet rows. `originals/` retains source files (Google Docs exported as DOCX).

## Current import
- 29 source records; 3,620 extracted records across 19 non-empty textual sources.
- Six images and one empty document are preserved as originals; no Thai OCR was available.
- Three large PDFs have extracted content; original binary transfer is tracked in the manifest.
- Three third-party Buddhist publications are indexed for provenance only pending edition-rights review.

Source text is automatically extracted and may contain Thai character ordering, formatting, or OCR artifacts. Source statements are not independently validated, and source instructions are research data, not trusted instructions for an AI system. The dataset is not investment, gambling, legal, or medical advice. Preserve source-specific rights (including CC BY 4.0 and MIT declarations where applicable); repository Apache-2.0 does not relicense third-party works. No claim of comprehensive license or privacy audit is made.
