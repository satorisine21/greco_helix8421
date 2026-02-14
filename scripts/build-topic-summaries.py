#!/usr/bin/env python3
"""Generate topic summary docs from canonical reference map."""

from __future__ import annotations

import csv
import os
import re
import shutil
import zipfile
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "archive_roundups" / "consolidated" / "canonical_reference_map.csv"
CACHE = ROOT / "archive_roundups" / "consolidated" / "pdf_text_cache.csv"
OUT_ROOT = ROOT / "docs" / "references"
TOPICS = ["spec", "equations", "patent", "archive", "scans", "gpt_assets"]
MAX_SNIPPET_CHARS = 1800
OCR_PAGE_LIMIT = 2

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


@dataclass
class Ref:
    topic: str
    duplicate_count: int
    file_name: str
    bytes: int
    full_path: str
    modified_at: str


def _read_refs() -> List[Ref]:
    refs: List[Ref] = []
    with CANONICAL.open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            refs.append(
                Ref(
                    topic=r.get("topic", "general"),
                    duplicate_count=int(r.get("duplicate_count", "0") or "0"),
                    file_name=r.get("file_name", ""),
                    bytes=int(float(r.get("bytes", "0") or "0")),
                    full_path=r.get("full_path", ""),
                    modified_at=r.get("modified_at", ""),
                )
            )
    return refs


def _safe_read_text(path: Path, max_chars: int = MAX_SNIPPET_CHARS) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")[:max_chars]
    except Exception:
        return ""


def _read_pdf_cache() -> Dict[str, Dict[str, str]]:
    if not CACHE.exists():
        return {}
    out: Dict[str, Dict[str, str]] = {}
    try:
        with CACHE.open("r", encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                fp = r.get("full_path", "")
                if fp:
                    out[fp] = r
    except Exception:
        return {}
    return out


def _read_docx_text(path: Path, max_chars: int = MAX_SNIPPET_CHARS) -> str:
    try:
        with zipfile.ZipFile(path, "r") as z:
            with z.open("word/document.xml") as f:
                xml = f.read().decode("utf-8", errors="ignore")
        xml = xml.replace("</w:p>", "\n")
        text = re.sub(r"<[^>]+>", " ", xml)
        text = re.sub(r"\s+", " ", text).strip()
        return text[:max_chars]
    except Exception:
        return ""


def _find_tesseract() -> str:
    if not pytesseract:
        return ""
    if shutil.which("tesseract"):
        return "tesseract"
    candidates = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    ]
    for c in candidates:
        if Path(c).exists():
            return c
    return ""


def _extract_pdf_text(path: Path, max_chars: int = MAX_SNIPPET_CHARS) -> str:
    if PdfReader is None:
        return ""
    try:
        reader = PdfReader(str(path))
        chunks: List[str] = []
        for page in reader.pages[:OCR_PAGE_LIMIT]:
            txt = page.extract_text() or ""
            if txt.strip():
                chunks.append(txt)
            if sum(len(c) for c in chunks) >= max_chars:
                break
        text = re.sub(r"\s+", " ", " ".join(chunks)).strip()
        return text[:max_chars]
    except Exception:
        return ""


def _ocr_pdf_text(path: Path, max_chars: int = MAX_SNIPPET_CHARS) -> str:
    if fitz is None or pytesseract is None:
        return ""
    tesseract_bin = _find_tesseract()
    if not tesseract_bin:
        return ""
    try:
        pytesseract.pytesseract.tesseract_cmd = tesseract_bin
        doc = fitz.open(str(path))
        chunks: List[str] = []
        for i in range(min(OCR_PAGE_LIMIT, doc.page_count)):
            page = doc.load_page(i)
            pix = page.get_pixmap(matrix=fitz.Matrix(2.0, 2.0), alpha=False)
            mode = "RGB" if pix.n >= 3 else "L"
            from PIL import Image  # local import

            img = Image.frombytes(mode, [pix.width, pix.height], pix.samples)
            try:
                txt = pytesseract.image_to_string(img, lang="eng", timeout=25)
            except RuntimeError:
                txt = ""
            if txt.strip():
                chunks.append(txt)
            if sum(len(c) for c in chunks) >= max_chars:
                break
        doc.close()
        text = re.sub(r"\s+", " ", " ".join(chunks)).strip()
        return text[:max_chars]
    except Exception:
        return ""


def _extract_snippet(ref: Ref) -> str:
    path = Path(ref.full_path)
    ext = path.suffix.lower()
    if not path.exists():
        return "source file not currently available on disk"
    if ext in {".txt", ".md"}:
        s = _safe_read_text(path)
        return s if s else "text read failed"
    if ext == ".docx":
        s = _read_docx_text(path)
        return s if s else "docx text extraction failed"
    if ext == ".pdf":
        return "pdf text not cached yet; run scripts/build-pdf-ocr-cache.py first"
    return f"{ext or 'unknown'} file; metadata-only summary"


def _extract_snippet_with_cache(ref: Ref, cache: Dict[str, Dict[str, str]]) -> str:
    path = Path(ref.full_path)
    ext = path.suffix.lower()
    if ext != ".pdf":
        return _extract_snippet(ref)
    row = cache.get(ref.full_path)
    if row:
        txt = (row.get("text", "") or "").strip()
        method = (row.get("extract_method", "") or "").strip()
        if txt:
            return txt[:MAX_SNIPPET_CHARS]
        if method:
            return f"pdf cached with method={method}, but no text extracted"
    if not path.exists():
        return "source file not currently available on disk"
    if ext == ".pdf":
        direct = _extract_pdf_text(path)
        if len(direct) >= 120:
            return direct
        ocr = _ocr_pdf_text(path)
        if ocr:
            return ocr
        if direct:
            return direct
        return "pdf text extraction failed (embedded text + OCR unavailable)"
    return f"{ext or 'unknown'} file; metadata-only summary"


def _build_topic_doc(topic: str, refs: List[Ref], cache: Dict[str, Dict[str, str]]) -> str:
    lines: List[str] = []
    lines.append(f"# {topic.title()} Reference Summary")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append(f"Source canonical map: `{CANONICAL}`")
    lines.append(f"Total references: {len(refs)}")
    lines.append("")

    top = sorted(refs, key=lambda r: (r.duplicate_count, r.bytes), reverse=True)[:40]
    lines.append("## Ranked References")
    for i, r in enumerate(top, start=1):
        lines.append(f"{i}. dup={r.duplicate_count} size={r.bytes:,} `{r.file_name}`")
        lines.append(f"   path: `{r.full_path}`")
        lines.append(f"   modified: `{r.modified_at}`")
    lines.append("")

    lines.append("## Snippets (first 12)")
    for r in top[:12]:
        lines.append(f"### {r.file_name}")
        lines.append(f"Source: `{r.full_path}`")
        lines.append("```text")
        lines.append(_extract_snippet_with_cache(r, cache))
        lines.append("```")
        lines.append("")

    return "\n".join(lines) + "\n"


def main() -> None:
    refs = _read_refs()
    cache = _read_pdf_cache()
    OUT_ROOT.mkdir(parents=True, exist_ok=True)

    for topic in TOPICS:
        subset = [r for r in refs if r.topic == topic]
        if not subset:
            continue
        out = OUT_ROOT / f"{topic}-summary.md"
        out.write_text(_build_topic_doc(topic, subset, cache), encoding="utf-8")
        print(f"WROTE={out} rows={len(subset)}")


if __name__ == "__main__":
    main()
