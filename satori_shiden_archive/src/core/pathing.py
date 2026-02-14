from __future__ import annotations

from pathlib import Path
from typing import Optional


def bucket_dir(store_root: Path, asset_id: str) -> Path:
    return store_root / asset_id[:2] / asset_id[2:4]


def manifest_path_for_id(store_root: Path, asset_id: str) -> Path:
    return bucket_dir(store_root, asset_id) / f"{asset_id}.json"


def asset_path_for_id_with_ext(store_root: Path, asset_id: str, extension: str) -> Path:
    ext = extension.lower() if extension else ".bin"
    return bucket_dir(store_root, asset_id) / f"{asset_id}{ext}"


def locate_asset_path(store_root: Path, asset_id: str) -> Optional[Path]:
    bucket = bucket_dir(store_root, asset_id)
    candidates = [p for p in sorted(bucket.glob(f"{asset_id}.*")) if p.name != f"{asset_id}.json"]
    if len(candidates) == 1:
        return candidates[0]
    return None
