from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from .models import AssetManifest


def write_manifest(path: Path, manifest: AssetManifest) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = manifest.to_serializable_dict()
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")


def load_manifest(path: Path) -> AssetManifest:
    payload: Dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return AssetManifest.model_validate(payload)
