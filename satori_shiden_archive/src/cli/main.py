from __future__ import annotations

import json
import shutil
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Optional

import typer
from rich.console import Console
from rich.table import Table
from tqdm import tqdm

from src.core.dedupe.dedupe import group_by_phash
from src.core.hash.hashing import compute_file_size, compute_phash, compute_sha256
from src.core.manifest.io import load_manifest, write_manifest
from src.core.manifest.models import AssetManifest, DedupeInfo, DerivativeInfo, HashInfo, WitnessInfo
<<<<<<< ours
=======
from src.core.normalize.routing import decide_route, target_path
>>>>>>> theirs
from src.core.pathing import asset_path_for_id_with_ext, locate_asset_path, manifest_path_for_id
from src.core.paths import find_repo_root, reports_dir, store_dir, thumbs_dir
from src.core.report.exporter import export_manifests
from src.core.scan.media import detect_media_type
from src.core.scan.scanner import iter_files
from src.core.thumbs.thumbnailer import generate_image_thumb, generate_pdf_preview
from src.core.witness.logger import build_witness_payload, get_git_commit, get_tool_versions, utc_now, write_witness

app = typer.Typer(help="Greco archive pipeline CLI.")
console = Console()


def write_index_line(index_path: Path, payload: Dict[str, str]) -> None:
    index_path.parent.mkdir(parents=True, exist_ok=True)
    with index_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, sort_keys=True))
        handle.write("\n")


@app.command()
def ingest(
    src: Path = typer.Option(..., help="Source path to scan."),
    collection: str = typer.Option(..., help="Collection name."),
    copy: bool = typer.Option(False, "--copy", help="Copy files into the store."),
    move: bool = typer.Option(False, "--move", help="Move files into the store."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Do not write files or manifests."),
) -> None:
    if copy and move:
        raise typer.BadParameter("Use either --copy or --move, not both.")
    if not src.exists():
        raise typer.BadParameter(f"Source path does not exist: {src}")

    repo_root = find_repo_root(Path.cwd())
    store_root = store_dir(repo_root)
    report_root = reports_dir(repo_root)
    run_id = uuid.uuid4().hex
    started_at = utc_now()

    counts = {"scanned": 0, "ingested": 0, "skipped": 0, "duplicates": 0, "conflicts": 0}
    index_path = report_root / "index.ndjson"
    tool_versions = get_tool_versions()
    git_commit = get_git_commit(repo_root)

    files = list(iter_files(src))
    console.print(f"[bold]Scanning {len(files)} files from {src}[/bold]")
    for path in tqdm(files, desc="Ingest"):
        counts["scanned"] += 1
        sha256 = compute_sha256(path)
        size = compute_file_size(path)

        existing_manifest_path = manifest_path_for_id(store_root, sha256)
        if existing_manifest_path.exists():
            counts["duplicates"] += 1
            continue

        target_path = asset_path_for_id_with_ext(store_root, sha256, path.suffix)
        found_existing_asset = locate_asset_path(store_root, sha256)
        if found_existing_asset and found_existing_asset != target_path:
            counts["conflicts"] += 1
            console.print(f"[yellow]Conflict: existing asset variant for {sha256}, skipped {path}[/yellow]")
            continue

        manifest = AssetManifest(
            asset_id=sha256,
            original_path=str(path),
            ingest_time_utc=datetime.now(timezone.utc),
            media_type=detect_media_type(path),
            tags=[],
            collection=collection,
            notes="",
            hashes=HashInfo(sha256=sha256, phash=None, size_bytes=size),
            dedupe=DedupeInfo(),
            witness=WitnessInfo(
                run_id=run_id,
                tool_versions=tool_versions,
                command=" ".join(sys.argv),
                git_commit=git_commit,
                context={"collection": collection, "dry_run": dry_run},
            ),
            derivatives=DerivativeInfo(),
            ocr=None,
        )

        if not dry_run:
            target_path.parent.mkdir(parents=True, exist_ok=True)
            if move:
                shutil.move(str(path), target_path)
            else:
                shutil.copy2(path, target_path)
            write_manifest(existing_manifest_path, manifest)
            write_index_line(
                index_path,
                {
                    "asset_id": sha256,
                    "manifest_path": str(existing_manifest_path.relative_to(repo_root)),
                    "collection": collection,
                    "ingest_time_utc": manifest.ingest_time_utc.isoformat(),
                },
            )

        counts["ingested"] += 1

    witness_payload = build_witness_payload(
        run_id=run_id,
        command=" ".join(sys.argv),
        repo_root=repo_root,
        counts=counts,
        context={"collection": collection, "source": str(src), "dry_run": dry_run},
        started_at=started_at,
        ended_at=utc_now(),
    )
    if not dry_run:
        write_witness(report_root, run_id, witness_payload)

    table = Table(title="Ingest Summary")
    table.add_column("Metric")
    table.add_column("Count", justify="right")
    for key, value in counts.items():
        table.add_row(key, str(value))
    console.print(table)


@app.command()
def thumbs(
    collection: str = typer.Option(..., help="Collection name."),
    max_size: int = typer.Option(1600, "--max", help="Max size for previews."),
    thumb_size: int = typer.Option(320, "--thumb", help="Thumbnail size."),
) -> None:
    repo_root = find_repo_root(Path.cwd())
    store_root = store_dir(repo_root)
    thumbs_root = thumbs_dir(repo_root)
    report_root = reports_dir(repo_root)
    run_id = uuid.uuid4().hex
    started_at = utc_now()

    counts = {"scanned": 0, "updated": 0, "skipped": 0, "errors": 0}
    manifests = load_manifests_for_collection(store_root, collection)

    for manifest in tqdm(manifests, desc="Thumbs"):
        counts["scanned"] += 1
        asset_path = locate_asset_path(store_root, manifest.asset_id)
        manifest_path = manifest_path_for_id(store_root, manifest.asset_id)
        if not asset_path or not manifest_path.exists():
            counts["errors"] += 1
            console.print(f"[yellow]Missing or ambiguous stored asset for {manifest.asset_id}[/yellow]")
            continue

        if manifest.media_type == "image":
            thumb_path = thumbs_root / f"{manifest.asset_id}.jpg"
            preview_path = thumbs_root / f"{manifest.asset_id}_preview.jpg"
            if thumb_path.exists() and preview_path.exists() and manifest.derivatives.thumb_path and manifest.derivatives.preview_path:
                counts["skipped"] += 1
                continue
            generate_image_thumb(asset_path, thumb_path, thumb_size)
            generate_image_thumb(asset_path, preview_path, max_size)
            manifest.derivatives.thumb_path = str(thumb_path.relative_to(repo_root))
            manifest.derivatives.preview_path = str(preview_path.relative_to(repo_root))
            counts["updated"] += 1
        elif manifest.media_type == "pdf":
            preview_path = thumbs_root / f"{manifest.asset_id}.png"
            if preview_path.exists() and manifest.derivatives.preview_path:
                counts["skipped"] += 1
                continue
            if generate_pdf_preview(asset_path, preview_path):
                manifest.derivatives.preview_path = str(preview_path.relative_to(repo_root))
                counts["updated"] += 1
            else:
                counts["skipped"] += 1
                continue
        else:
            counts["skipped"] += 1
            continue

        write_manifest(manifest_path, manifest)

    write_witness(
        report_root,
        run_id,
        build_witness_payload(
            run_id=run_id,
            command=" ".join(sys.argv),
            repo_root=repo_root,
            counts=counts,
            context={"collection": collection, "max": max_size, "thumb": thumb_size},
            started_at=started_at,
            ended_at=utc_now(),
        ),
    )
    console.print(f"Updated {counts['updated']} manifests.")


@app.command()
def dedupe(
    collection: str = typer.Option(..., help="Collection name."),
    phash_threshold: int = typer.Option(6, "--phash-threshold", help="Max pHash distance."),
) -> None:
    repo_root = find_repo_root(Path.cwd())
    store_root = store_dir(repo_root)
    report_root = reports_dir(repo_root)
    run_id = uuid.uuid4().hex
    started_at = utc_now()

    counts = {"scanned": 0, "grouped": 0, "updated": 0, "errors": 0}
    manifests = load_manifests_for_collection(store_root, collection)
    manifest_by_id = {m.asset_id: m for m in manifests}
    phashes: Dict[str, str] = {}

    for manifest in tqdm(manifests, desc="Compute pHash"):
        counts["scanned"] += 1
        if manifest.media_type != "image":
            continue

        asset_path = locate_asset_path(store_root, manifest.asset_id)
        manifest_path = manifest_path_for_id(store_root, manifest.asset_id)
        if not asset_path or not manifest_path.exists():
            counts["errors"] += 1
            continue

        if not manifest.hashes.phash:
            manifest.hashes.phash = compute_phash(asset_path)
            write_manifest(manifest_path, manifest)
            counts["updated"] += 1
        if manifest.hashes.phash:
            phashes[manifest.asset_id] = manifest.hashes.phash

    dedupe_report = []
    for group in group_by_phash(phashes, phash_threshold):
        counts["grouped"] += 1
        canonical_id = group.canonical_id

        canonical = manifest_by_id.get(canonical_id)
        if canonical:
            canonical.dedupe.canonical_id = canonical_id
            canonical.dedupe.variant_of = None
            canonical.dedupe.similarity_score = None
            canonical_manifest_path = manifest_path_for_id(store_root, canonical.asset_id)
            if canonical_manifest_path.exists():
                write_manifest(canonical_manifest_path, canonical)

        for variant_id in group.variants:
            variant = manifest_by_id.get(variant_id)
            if not variant:
                continue
            variant.dedupe.canonical_id = canonical_id
            variant.dedupe.variant_of = canonical_id
            variant.dedupe.similarity_score = group.scores.get(variant_id)
            variant_manifest_path = manifest_path_for_id(store_root, variant.asset_id)
            if variant_manifest_path.exists():
                write_manifest(variant_manifest_path, variant)

        dedupe_report.append({"canonical_id": canonical_id, "variants": group.variants, "scores": group.scores})

    report_root.mkdir(parents=True, exist_ok=True)
    report_path = report_root / f"dedupe_{datetime.now(timezone.utc).date().isoformat()}.json"
    report_path.write_text(json.dumps(dedupe_report, indent=2, sort_keys=True), encoding="utf-8")

    write_witness(
        report_root,
        run_id,
        build_witness_payload(
            run_id=run_id,
            command=" ".join(sys.argv),
            repo_root=repo_root,
            counts=counts,
            context={"collection": collection, "threshold": phash_threshold},
            started_at=started_at,
            ended_at=utc_now(),
        ),
    )
    console.print(f"Wrote dedupe report to {report_path}.")


@app.command()
def export(
    collection: str = typer.Option(..., help="Collection name."),
    out: Path = typer.Option(..., help="Output directory."),
) -> None:
    repo_root = find_repo_root(Path.cwd())
    store_root = store_dir(repo_root)
    report_root = reports_dir(repo_root)
    run_id = uuid.uuid4().hex
    started_at = utc_now()

    manifests = load_manifests_for_collection(store_root, collection)
    export_manifests(manifests, out, collection)

    write_witness(
        report_root,
        run_id,
        build_witness_payload(
            run_id=run_id,
            command=" ".join(sys.argv),
            repo_root=repo_root,
            counts={"exported": len(manifests)},
            context={"collection": collection, "output": str(out)},
            started_at=started_at,
            ended_at=utc_now(),
        ),
    )
    console.print(f"Exported {len(manifests)} manifests to {out}.")


@app.command(name="pdf-notes")
def pdf_notes(
    source: Path = typer.Option(..., "--in", help="Notes directory or file."),
    out: Path = typer.Option(..., "--out", help="Output directory."),
) -> None:
    from reportlab.lib.pagesizes import LETTER
    from reportlab.pdfgen import canvas

    repo_root = find_repo_root(Path.cwd())
    report_root = reports_dir(repo_root)
    run_id = uuid.uuid4().hex
    started_at = utc_now()

    files = sorted(source.glob("*.txt")) if source.is_dir() else [source]
    out.mkdir(parents=True, exist_ok=True)

    counts = {"processed": 0, "skipped": 0}
    for path in tqdm(files, desc="PDF Notes"):
        pdf_path = out / f"{path.stem}.pdf"
        if pdf_path.exists():
            counts["skipped"] += 1
            console.print(f"[yellow]Skipped existing PDF (no overwrite): {pdf_path}[/yellow]")
            continue

        counts["processed"] += 1
        c = canvas.Canvas(str(pdf_path), pagesize=LETTER)
        _, height = LETTER
        y = height - 72
        c.setFont("Helvetica-Bold", 12)
        for label in ("WHERE:", "WHEN:", "WHY:"):
            c.drawString(72, y, label)
            y -= 18
        y -= 18

        c.setFont("Helvetica", 10)
        for line in path.read_text(encoding="utf-8").splitlines():
            if y <= 72:
                c.showPage()
                y = height - 72
                c.setFont("Helvetica", 10)
            c.drawString(72, y, line)
            y -= 14
        c.save()

    write_witness(
        report_root,
        run_id,
        build_witness_payload(
            run_id=run_id,
            command=" ".join(sys.argv),
            repo_root=repo_root,
            counts=counts,
            context={"input": str(source), "output": str(out)},
            started_at=started_at,
            ended_at=utc_now(),
        ),
    )
    console.print(f"Generated {counts['processed']} PDFs in {out}.")


<<<<<<< ours
=======
@app.command(name="triage-material")
def triage_material(
    src: Path = typer.Option(..., help="Folder containing new uploaded material."),
    apply: bool = typer.Option(False, "--apply", help="Copy files into routed targets."),
    move: bool = typer.Option(False, "--move", help="Move files into routed targets (implies --apply)."),
) -> None:
    if move:
        apply = True
    if not src.exists() or not src.is_dir():
        raise typer.BadParameter(f"Source directory does not exist: {src}")

    repo_root = find_repo_root(Path.cwd())
    report_root = reports_dir(repo_root)
    run_id = uuid.uuid4().hex
    started_at = utc_now()

    candidates = list(iter_files(src))
    counts = {"scanned": 0, "routed": 0, "unclassified": 0, "conflicts": 0}
    decisions = []

    for file_path in tqdm(candidates, desc="Triage"):
        counts["scanned"] += 1
        decision = decide_route(file_path)
        destination = target_path(repo_root, decision)
        if decision.route == "unclassified":
            counts["unclassified"] += 1

        item = {
            "source": str(file_path),
            "route": decision.route,
            "confidence": decision.confidence,
            "destination": str(destination),
            "applied": False,
        }

        if apply:
            destination.parent.mkdir(parents=True, exist_ok=True)
            if destination.exists():
                counts["conflicts"] += 1
                item["conflict"] = "destination_exists"
            else:
                if move:
                    shutil.move(str(file_path), destination)
                else:
                    shutil.copy2(file_path, destination)
                item["applied"] = True
                counts["routed"] += 1

        decisions.append(item)

    report_root.mkdir(parents=True, exist_ok=True)
    triage_report = report_root / f"triage_{run_id}.json"
    triage_report.write_text(json.dumps(decisions, indent=2, sort_keys=True), encoding="utf-8")

    write_witness(
        report_root,
        run_id,
        build_witness_payload(
            run_id=run_id,
            command=" ".join(sys.argv),
            repo_root=repo_root,
            counts=counts,
            context={"src": str(src), "apply": apply, "move": move, "report": str(triage_report)},
            started_at=started_at,
            ended_at=utc_now(),
        ),
    )

    console.print(f"Triage complete. Report: {triage_report}")


>>>>>>> theirs
if __name__ == "__main__":
    app()
