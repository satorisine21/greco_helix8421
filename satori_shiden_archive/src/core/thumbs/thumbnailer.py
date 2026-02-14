from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from PIL import Image


def generate_image_thumb(source: Path, destination: Path, max_size: int) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as image:
        image = image.convert("RGB")
        image.thumbnail((max_size, max_size))
        image.save(destination, format="JPEG", quality=90, optimize=True)


def generate_pdf_preview(source: Path, destination: Path) -> bool:
    if not shutil.which("pdftoppm"):
        return False
    destination.parent.mkdir(parents=True, exist_ok=True)
    prefix = destination.with_suffix("")
    try:
        subprocess.check_call(
            ["pdftoppm", "-f", "1", "-singlefile", "-png", str(source), str(prefix)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except subprocess.CalledProcessError:
        return False

    generated = prefix.with_suffix(".png")
    if generated != destination and generated.exists():
        generated.replace(destination)
    return destination.exists()
