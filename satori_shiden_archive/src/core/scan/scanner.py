from __future__ import annotations

from pathlib import Path
from typing import Iterable


def iter_files(root: Path) -> Iterable[Path]:
    """Yield files in deterministic order for reproducible runs."""
    for path in sorted(root.rglob("*")):
        if path.is_file():
            yield path
