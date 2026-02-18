from __future__ import annotations

from pathlib import Path


def find_repo_root(start: Path) -> Path:
    current = start.resolve()
    for parent in [current] + list(current.parents):
        if (parent / ".git").exists():
            return parent
    return start.resolve()


def data_dir(repo_root: Path) -> Path:
    return repo_root / "data"


def reports_dir(repo_root: Path) -> Path:
    return data_dir(repo_root) / "_reports"


def store_dir(repo_root: Path) -> Path:
    return data_dir(repo_root) / "_store"


def thumbs_dir(repo_root: Path) -> Path:
    return data_dir(repo_root) / "_thumbs"
