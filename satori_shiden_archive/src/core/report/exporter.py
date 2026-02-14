from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Iterable

from ..manifest.models import AssetManifest


def export_manifests(manifests: Iterable[AssetManifest], output_dir: Path, prefix: str) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    ndjson_path = output_dir / f"{prefix}_manifest.ndjson"
    csv_path = output_dir / f"{prefix}_manifest.csv"

    manifests_list = list(manifests)
    with ndjson_path.open("w", encoding="utf-8") as handle:
        for manifest in manifests_list:
            handle.write(json.dumps(manifest.to_serializable_dict(), sort_keys=True))
            handle.write("\n")

    if not manifests_list:
        csv_path.write_text("", encoding="utf-8")
        return

    fieldnames = sorted(manifests_list[0].to_serializable_dict().keys())
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for manifest in manifests_list:
            row = manifest.to_serializable_dict()
            writer.writerow({key: json.dumps(value) if isinstance(value, (dict, list)) else value for key, value in row.items()})
