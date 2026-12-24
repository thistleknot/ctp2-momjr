"""vlm_probe.py - time one Ollama vision call on one guide page, cold then warm.

Scratch probe. NO GOVERNING SPEC. Basis: operator 2026-12-18 ("can you fix this", VLM timeouts).
Usage: python -I vlm_probe.py <model> <pdf_page_1_based> [prompt]
Guarantee: prints seconds and the first 300 chars for each of two calls; no state written.
"""
import base64
import sys
import time

import fitz
import requests

GUIDE_PDF = "H:/mom/Master-of-Magic_Guide_DOS_EN_Primas-Strategy-Guide.pdf"
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MAX_PX = 1536
PAGE_DPI = 110

model = sys.argv[1]
page_number = int(sys.argv[2])
prompt = sys.argv[3] if len(sys.argv) > 3 else "Transcribe all the text on this page exactly. Output only the text."

page = fitz.open(GUIDE_PDF)[page_number - 1]
pix = page.get_pixmap(dpi=PAGE_DPI)
scale = min(1.0, MAX_PX / max(pix.width, pix.height))
if scale < 1.0:
    pix = page.get_pixmap(matrix=fitz.Matrix(PAGE_DPI / 72 * scale, PAGE_DPI / 72 * scale))
image_b64 = base64.b64encode(pix.tobytes("png")).decode()
print("image", pix.width, "x", pix.height, "b64 chars", len(image_b64))

payload = {
    "model": model,
    "prompt": prompt,
    "images": [image_b64],
    "stream": False,
    "options": {"num_ctx": 8192, "num_predict": 1024},
}
for label in ("cold", "warm"):
    started = time.time()
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=(10, 600))
        data = response.json()
        text = data.get("response", "") or data.get("thinking", "")
        print(label, round(time.time() - started, 1), "s | status", response.status_code,
              "| chars", len(text), "|", text[:300].replace("\n", " "))
    except Exception as exc:
        print(label, round(time.time() - started, 1), "s | ERROR", repr(exc))
