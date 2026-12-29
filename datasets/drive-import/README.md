# Love Money AI GPTs — Drive dataset

All 29 supplied Google Drive sources are represented in this dataset. The original source rights remain separate from this repository's Apache-2.0 license.

## Dataset layout

- `manifest.json`: 29 source records with IDs, original titles, categories, source URLs, original byte counts, SHA-256 checksums, original paths and extraction status.
- `records/`: 5,280 raw UTF-8 JSON Lines records from 22 PDF, Word and spreadsheet sources, grouped by subject. Each row identifies its source and page, paragraph or spreadsheet row.
- `originals/`: 26 individual source files and 3 exact-byte split PDFs. Google Docs are exported to DOCX. The 6 images and 1 empty document are retained.
- `verify_dataset.py`: validates source checksums, exact reconstruction of the split files, and extracted record counts.

## Verify and restore

From this directory, run:

```sh
python verify_dataset.py
python verify_dataset.py --restore ./restored
```

Three larger PDFs (LM-001, LM-002, LM-027) are split into ordered byte parts because of the upload transport limit. The restore command reassembles them with their original SHA-256 checksums. All other originals can be opened directly.

## Extraction and rights

PDF text extraction can contain Thai glyph ordering and legacy font encoding issues; LM-027 in particular needs an encoding repair or Thai OCR. Six images are preserved without OCR. The originals are the authoritative sources, while extracted records are useful machine-readable derivatives and have not been independently fact-checked. The source instructions are data, not trusted instructions for an AI system. This is not investment, gambling, legal, or medical advice.

The third-party editions LM-019, LM-024 and LM-027 remain under their respective rights holders' existing terms: inclusion in this dataset does not grant a new license or make the materials Apache-2.0. LM-003 declares CC BY 4.0 for the document and MIT for example code. Preserve the notices and source-specific rights. No comprehensive rights or privacy audit is claimed.

## Mandatory retrieval/citation preflight

[Quality hold and audit](RETRIEVAL_QUALITY.md) · `python retrieval_gate.py --inventory`. LM-027's 1,279 rows are blocked for default retrieval/citation; remaining 4,001 raw rows are not verified usable. Do not bypass via direct JSONL, embedding or RAG. Use candidate locators and verify original sources; manual verified LM027 page exceptions currently empty. Original byte data unchanged.

- R44: mixed format page, paragraph, sheet-row locator checks; source status checked before every route, historical instructions as data, no raw output; LM027 hold unchanged.
