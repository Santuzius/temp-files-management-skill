"""Extract the text of a PDF with a page marker before each page.

Usage: python pdf_to_txt.py SRC.pdf DST.txt (requires pypdf).
"""
import sys

from pypdf import PdfReader

src, dst = sys.argv[1], sys.argv[2]
reader = PdfReader(src)
with open(dst, "w", encoding="utf-8") as out:
    for number, page in enumerate(reader.pages, 1):
        out.write(f"\n=== Page {number} ===\n")
        out.write(page.extract_text() or "")
