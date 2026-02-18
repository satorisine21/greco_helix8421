#!/usr/bin/env python3
"""Extract PDF text/OCR cache from canonical references (focused and resumable)."""

from __future__ import annotations

import argparse
import csv
import re
import shutil
from pathlib import Path
from typing import Dict, List

try:
    import fitz  # type: ignore
except Exception:
    fitz = None  # type: ignore

try:
    from pypdf import PdfReader  # type: ignore
except Exception:
    PdfReader = None  # type: ignore

try:
    import pytesseract  # type: ignore
except Exception:
    pytesseract = None  # type: ignore

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "archive_roundups" / "consolidated" / "canonical_reference_map.csv"
CACHE = ROOT / "archive_roundups" / "consolidated" / "pdf_text_cache.csv"


def find_tesseract() -> str:
    if not pytesseract:
        return ""
    if shutil.which("tesseract"):
        return "tesseract"
    for c in [r"C:\Program Files\Tesseract-OCR\tesseract.exe", r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"]:
        if Path(c).exists():
            return c
    return ""


def read_existing_cache() -> Dict[str, Dict[str, str]]:
    if not CACHE.exists():
        return {}
    rows: Dict[str, Dict[str, str]] = {}
    with CACHE.open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            rows[r.get("full_path", "")] = r
    return rows


def extract_pdf_text(path: Path, page_limit: int, max_chars: int) -> Dict[str, str]:
    direct = ""
    if PdfReader is not None:
        try:
            reader = PdfReader(str(path))
            parts: List[str] = []
            for p in reader.pages[:page_limit]:
                t = (p.extract_text() or "").strip()
                if t:
                    parts.append(t)
                if sum(len(x) for x in parts) >= max_chars:
                    break
            direct = re.sub(r"\s+", " ", " ".join(parts)).strip()[:max_chars]
        except Exception:
            direct = ""

    if len(direct) >= 120:
        return {"method": "pypdf", "text": direct}

    tesseract_cmd = find_tesseract()
    if not tesseract_cmd or fitz is None or pytesseract is None:
        return {"method": "pypdf_partial" if direct else "none", "text": direct}

    try:
        from PIL import Image  # type: ignore

        pytesseract.pytesseract.tesseract_cmd = tesseract_cmd
        doc = fitz.open(str(path))
        ocr_parts: List[str] = []
        for i in range(min(page_limit, doc.page_count)):
            page = doc.load_page(i)
            pix = page.get_pixmap(matrix=fitz.Matrix(2.0, 2.0), alpha=False)
            mode = "RGB" if pix.n >= 3 else "L"
            img = Image.frombytes(mode, [pix.width, pix.height], pix.samples)
            try:
                txt = pytesseract.image_to_string(img, lang="eng", timeout=25).strip()
            except RuntimeError:
                txt = ""
            if txt:
                ocr_parts.append(txt)
            if sum(len(x) for x in ocr_parts) >= max_chars:
                break
        doc.close()
        ocr_text = re.sub(r"\s+", " ", " ".join(ocr_parts)).strip()[:max_chars]
        if ocr_text:
            return {"method": "ocr", "text": ocr_text}
    except Exception:
        pass

    return {"method": "pypdf_partial" if direct else "none", "text": direct}


def main() -> None:
    p = argparse.ArgumentParser(description="Build OCR/text cache for canonical PDF refs")
    p.add_argument("--topics", default="equations,scans", help="comma-separated topics")
    p.add_argument("--top", type=int, default=40, help="max PDFs per topic")
    p.add_argument("--pages", type=int, default=2, help="pages per pdf")
    p.add_argument("--max-chars", type=int, default=2000, help="max chars per extraction")
    p.add_argument("--force", action="store_true", help="re-extract even if cached")
    args = p.parse_args()

    topics = {t.strip() for t in args.topics.split(",") if t.strip()}

    existing = read_existing_cache()
    pending: List[Dict[str, str]] = []

    with CANONICAL.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    for topic in topics:
        subset = [r for r in rows if r.get("topic") == topic and (r.get("full_path", "").lower().endswith(".pdf"))]
        subset = sorted(subset, key=lambda r: (int(r.get("duplicate_count", "0") or "0"), int(float(r.get("bytes", "0") or "0"))), reverse=True)[: args.top]
        pending.extend(subset)

    out_rows = dict(existing)
    for r in pending:
        fp = r.get("full_path", "")
        if not fp:
            continue
        if (not args.force) and fp in out_rows and out_rows[fp].get("text"):
            continue
        if "\\CrossDevice\\" in fp:
            out_rows[fp] = {
                "full_path": fp,
                "topic": r.get("topic", ""),
                "file_name": r.get("file_name", ""),
                "bytes": r.get("bytes", "0"),
                "extract_method": "skipped_crossdevice",
                "text": "",
            }
            continue
        path = Path(fp)
        if not path.exists():
            out_rows[fp] = {
                "full_path": fp,
                "topic": r.get("topic", ""),
                "file_name": r.get("file_name", ""),
                "bytes": r.get("bytes", "0"),
                "extract_method": "missing",
                "text": "",
            }
            continue
        got = extract_pdf_text(path, args.pages, args.max_chars)
        out_rows[fp] = {
            "full_path": fp,
            "topic": r.get("topic", ""),
            "file_name": r.get("file_name", ""),
            "bytes": r.get("bytes", "0"),
            "extract_method": got["method"],
            "text": got["text"],
        }
        print(f"EXTRACTED {got['method']} :: {fp}")

    CACHE.parent.mkdir(parents=True, exist_ok=True)
    with CACHE.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["full_path", "topic", "file_name", "bytes", "extract_method", "text"])
        w.writeheader()
        for row in sorted(out_rows.values(), key=lambda x: (x.get("topic", ""), x.get("file_name", ""))):
            w.writerow(row)

    print(f"CACHE={CACHE}")
    print(f"ROWS={len(out_rows)}")


if __name__ == "__main__":
    main()
