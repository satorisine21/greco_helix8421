from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Optional

from PIL import Image
import imagehash


CHUNK_SIZE = 1024 * 1024


def compute_sha256(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        while True:
            chunk = handle.read(CHUNK_SIZE)
            if not chunk:
                break
            hasher.update(chunk)
    return hasher.hexdigest()


def compute_file_size(path: Path) -> int:
    return path.stat().st_size


def compute_phash(path: Path) -> Optional[str]:
    with Image.open(path) as image:
        return str(imagehash.phash(image))
