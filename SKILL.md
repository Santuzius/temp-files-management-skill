---
name: temp-files-management
description: Where and how to keep scratch files, task outputs and source documents inside a project's temp/ folder, including text extraction of PDF and HTML sources into temp/sources/. Use before writing any scratch file, log, one-off script, downloaded paper or text extraction in a project, and when cleaning up after a task.
---

# Temporary files

Scratch work lives in one git-ignored folder per project, `temp/`, laid out so that anything still needed can be found by date and purpose and anything finished can be deleted without a second thought.

## The folder

- **No `temp/` yet:** ask the user whether to create it and add it to `.gitignore`, instead of writing to `/tmp/`. A few projects do not want this; the user says so.
- **A file directly in `temp/`** is disposable: delete it as soon as its task ends.
- **Anything that outlives its task** goes into one folder per purpose, named by start date and purpose, for example `temp/2026-10-28_server_calibration/`. Its scripts, logs and outputs stay together, and scripts write next to themselves.
- **No backup copies** of what git already holds.
- **Repositories to read** are cloned into a task folder and removed afterwards.
- **Exceptions:** `temp/sources/` (below) and paths that a build or a tracked script hard-codes, such as `temp/figures/`, may live outside this scheme.

## Sources: `temp/sources/`

- PDFs and their text extractions go into `temp/sources/`, without a date and without duplicates.
- Name a file after the citation key of its bibliography entry where one exists (`smith_forecasting_2021.pdf`, `smith_forecasting_2021.txt`), so a citation leads straight to its text. Split very long books into one file per chapter (`<key>_ch05.txt`).
- If several repositories belong together (for example code and thesis), one of them holds `temp/sources/` and the others link to it.
- Before downloading or extracting, check whether the file is already there.

## Extracting text

Always keep page markers in an extraction, so pinpoints and page numbers can be cited later.

- **PDF:** `scripts/pdf_to_txt.py SRC DST` writes the text with a `=== Page N ===` line before each page (needs `pypdf`). Run it with the project's Python environment.
- **Encrypted or garbled PDF:** `pdftotext -layout SRC DST` from poppler-utils keeps the layout and handles most encryption.
- **HTML (saved web pages, reference-manager snapshots):** strip the markup with a small `html.parser` script and keep headings as lines of their own, so sections can be found.
- **Untrusted downloads:** put each in its own empty folder, keep your scripts elsewhere, and pass paths as arguments.

## Cleaning up

At the end of a task, delete the loose files in `temp/` that belonged to it. Keep a dated task folder only if its results are still needed; say so when you keep it.
