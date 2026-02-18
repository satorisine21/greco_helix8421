from __future__ import annotations

from pathlib import Path

import magic


EXT_MEDIA_MAP = {
    ".pdf": "pdf",
    ".txt": "text",
    ".md": "text",
    ".doc": "doc",
    ".docx": "doc",
    ".rtf": "doc",
}


def detect_media_type(path: Path) -> str:
    """Detect media type using libmagic first, then extension fallback."""
    try:
        mime = magic.from_file(str(path), mime=True)
    except Exception:
        mime = ""

    if mime.startswith("image/"):
        return "image"
    if mime == "application/pdf":
        return "pdf"
    if mime.startswith("text/"):
        return "text"
    if "officedocument" in mime or mime in {"application/msword", "application/rtf"}:
        return "doc"

    ext = path.suffix.lower()
    return EXT_MEDIA_MAP.get(ext, "unknown")
