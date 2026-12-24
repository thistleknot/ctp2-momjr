"""ocr_range.py - OCR a 1-based inclusive page range of the Prima MoM guide with rapidocr.

Scratch helper. NO GOVERNING SPEC. Basis: operator instruction 2026-12-18 (extract the MoM guide).
Usage: python -I ocr_range.py <first_page> <last_page> <out.md>
Require: guide PDF exists at the fixed H:/mom path; rapidocr_onnxruntime and fitz installed.
Guarantee: each page is flushed to the output file as soon as it is read.
"""
import sys
import time

import fitz
from rapidocr_onnxruntime import RapidOCR

GUIDE_PDF = "H:/mom/Master-of-Magic_Guide_DOS_EN_Primas-Strategy-Guide.pdf"
DPI = 150

first_page, last_page, out_path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
doc = fitz.open(GUIDE_PDF)
ocr = RapidOCR()
started = time.time()
with open(out_path, "w", encoding="utf-8") as out:
    for page_index in range(first_page - 1, last_page):
        doc[page_index].get_pixmap(dpi=DPI).save("q.png")
        result, _ = ocr("q.png")
        lines = [row[1] for row in (result or [])]
        out.write(f"\n\n## pdf page {page_index + 1}\n" + "\n".join(lines))
        out.flush()
print("secs", round(time.time() - started), "pages", last_page - first_page + 1)
