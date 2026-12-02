#!/usr/bin/env python3
"""Build the GRECO Receipt Island: an LLM-traversable receipt of this repo.

Walks every tracked file, hashes it, sorts it into a topic, and pulls a short
summary (plus a text excerpt for readable files). Writes:

  island/receipt.json  machine receipt: topics -> files, sha256, summary, excerpt
  island/llms.txt      plain index a model can read top to bottom
  island/RECEIPT.md    human-readable receipt

island/ETIQUETTE.md (hand-written) holds the rules every model follows.

Usage:
  python3 scripts/build-island-receipt.py
"""

from __future__ import annotations

import ast
import csv
import hashlib
import io
import json
import re
import subprocess
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "island"

# (prefix, topic id, title). First match wins; order matters.
TOPICS = [
    ("README.md", "kernel", "GRECO Kernel Seed"),
    ("greco_verify.py", "verify", "GRECO Verify Gate"),
    ("tests/", "verify", "GRECO Verify Gate"),
    ("docs/greco-verify", "verify", "GRECO Verify Gate"),
    ("greco-governor-examples/", "governor", "GRECO Governor and Commit Ledger"),
    ("greco-failure-atlas/", "atlas", "GRECO Failure Atlas"),
    ("greco-chelix-10ai/", "chelix", "GRECO-CHELIX-10AI"),
    ("greco-green-zone-robotics/", "greenzone", "GRECO Green Zone Robotics"),
    ("docs/grecoarmour21/", "armour", "GRECO Armour 21"),
    ("notes/", "armour", "GRECO Armour 21"),
    ("satori_shiden_archive/", "satori", "GRECO Satori Shiden Archive"),
    ("ibm-treasure-pipeline/", "ibm", "GRECO Reverse Radius (IBM Archive)"),
    ("docs/ibm-", "ibm", "GRECO Reverse Radius (IBM Archive)"),
    ("docs/reverse-radius", "ibm", "GRECO Reverse Radius (IBM Archive)"),
    ("archive_roundups/knowledge/", "knowledge", "GRECO Knowledge Harvest"),
    ("archive_roundups/", "roundups", "GRECO Archive Roundups"),
    ("release/", "release", "GRECO Release Packets"),
    ("reports/", "reports", "GRECO Reports"),
    ("docs/", "docs", "GRECO Briefs and Design Docs"),
    ("scripts/", "tooling", "GRECO Tooling"),
    ("tools/", "tooling", "GRECO Tooling"),
    ("sql/", "tooling", "GRECO Tooling"),
    ("app/", "tooling", "GRECO Tooling"),
    (".github/", "tooling", "GRECO Tooling"),
    ("island/", "island", "GRECO Receipt Island"),
]
DEFAULT_TOPIC = ("loose", "GRECO Loose Shards")

TEXT_EXCERPT = {".md", ".py", ".ts", ".tsx", ".mjs", ".js", ".sh", ".sql", ".yml", ".yaml", ".txt", ".ps1"}
EXCERPT_CHARS = 700
MAX_READ = 400_000
# Folders whose text is personal harvest material: receipt them, don't excerpt them.
NO_EXCERPT_PREFIXES = ("archive_roundups/",)


def tracked_files() -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
    return sorted(p for p in out.decode().split("\0") if p and not p.startswith("island/"))


def topic_for(path: str) -> tuple[str, str]:
    for prefix, tid, title in TOPICS:
        if path == prefix or path.startswith(prefix):
            return tid, title
    return DEFAULT_TOPIC


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def summarize(path: str, raw: bytes) -> tuple[str, str]:
    """Return (summary, excerpt)."""
    ext = Path(path).suffix.lower()
    size = len(raw)
    if b"\0" in raw[:2048] or ext in {".jpg", ".jpeg", ".png", ".pdf", ".zip", ".db", ".lnk", ".gbv"}:
        kind = ext.lstrip(".").upper() or "binary"
        return f"{kind} file, {size:,} bytes. Receipted by hash only.", ""
    text = raw[:MAX_READ].decode("utf-8", errors="replace").lstrip("\ufeff")
    summary = ""
    if ext == ".md":
        heading = next((l.lstrip("# ").strip() for l in text.splitlines() if l.startswith("#")), "")
        paras = [clean(p) for p in re.split(r"\n\s*\n", text) if p.strip() and not p.lstrip().startswith(("#", "```", "|", "-", "*"))]
        summary = " — ".join(x for x in (heading, paras[0][:240] if paras else "") if x)
    elif ext == ".py":
        try:
            doc = ast.get_docstring(ast.parse(text)) or ""
        except SyntaxError:
            doc = ""
        funcs = re.findall(r"^def (\w+)", text, re.M)
        summary = clean(doc.split("\n\n")[0]) if doc else ""
        if funcs:
            summary = (summary + " " if summary else "") + "Defines: " + ", ".join(funcs[:8]) + ("…" if len(funcs) > 8 else "")
    elif ext == ".csv":
        rows = list(csv.reader(io.StringIO(text)))
        header = rows[0] if rows else []
        summary = f"CSV table, {max(len(rows) - 1, 0):,} rows. Columns: {', '.join(header[:10])}"
    elif ext == ".json":
        try:
            data = json.loads(text)
            if isinstance(data, dict):
                summary = "JSON object with keys: " + ", ".join(list(data)[:12])
            elif isinstance(data, list):
                summary = f"JSON list of {len(data)} items"
        except ValueError:
            summary = "JSON (could not parse)"
    if not summary:
        first = next((clean(l) for l in text.splitlines() if l.strip()), "")
        summary = first[:240] or f"{ext or 'text'} file, {size:,} bytes"
    excerpt = ""
    if ext in TEXT_EXCERPT and not path.startswith(NO_EXCERPT_PREFIXES):
        excerpt = text[:EXCERPT_CHARS].strip()
    return summary[:400], excerpt


def main() -> None:
    topics: "OrderedDict[str, dict]" = OrderedDict()
    for tid, title in [(t[1], t[2]) for t in TOPICS] + [DEFAULT_TOPIC]:
        topics.setdefault(tid, {"id": tid, "title": title, "files": []})
    ledger = hashlib.sha256()
    total = 0
    for path in tracked_files():
        fp = ROOT / path
        if fp.is_symlink():
            target = str(fp.readlink())
            raw = target.encode()
            summary, excerpt = f"Symlink to {Path(target).name} (target lives outside this repo). Receipted by link text.", ""
        else:
            raw = fp.read_bytes()
            summary, excerpt = summarize(path, raw)
        digest = hashlib.sha256(raw).hexdigest()
        ledger.update(f"{digest}  {path}\n".encode())
        total += len(raw)
        tid, _ = topic_for(path)
        entry = {"path": path, "sha256": digest, "bytes": len(raw), "summary": summary}
        if excerpt:
            entry["excerpt"] = excerpt
        if re.search(rb"^<<<<<<< ", raw, re.M) and re.search(rb"^>>>>>>> ", raw, re.M):
            entry["flags"] = ["merge-conflict"]
        topics[tid]["files"].append(entry)

    topic_list = [t for t in topics.values() if t["files"]]
    for t in topic_list:
        t["count"] = len(t["files"])
        t["bytes"] = sum(f["bytes"] for f in t["files"])
        def rank(f: dict) -> tuple:
            name = Path(f["path"]).name.lower()
            return (name != "readme.md", not f["path"].endswith(".md"), not f.get("excerpt"), f["path"].count("/"), f["path"])
        lead = min(t["files"], key=rank)
        t["landmark"] = lead["path"]
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    flagged = [f["path"] for t in topic_list for f in t["files"] if f.get("flags")]
    receipt = {
        "island": "GRECO Receipt Island",
        "repo": "greco_helix8421",
        "commit": commit,
        "file_count": sum(t["count"] for t in topic_list),
        "total_bytes": total,
        "ledger_sha256": ledger.hexdigest(),
        "flagged": flagged,
        "how_to_traverse": "Read topics in order. Each file has sha256, summary and, for readable text, an excerpt. Cite paths when you answer.",
        "topics": topic_list,
    }
    OUT.mkdir(exist_ok=True)
    (OUT / "receipt.json").write_text(json.dumps(receipt, ensure_ascii=False) + "\n")

    lines = [f"# {receipt['island']}", "", f"> Receipt of {receipt['repo']} @ {commit}: {receipt['file_count']} files, ledger sha256 {receipt['ledger_sha256']}", "",
             "Traverse topic by topic. Full detail per file is in island/receipt.json.",
             "Etiquette is mandatory for every model: read island/ETIQUETTE.md before answering anything about this island.", ""]
    for t in topic_list:
        lines += [f"## {t['title']} ({t['count']} files)", ""]
        for f in t["files"][:40]:
            lines.append(f"- {f['path']}: {f['summary'][:160]}")
        if t["count"] > 40:
            lines.append(f"- … {t['count'] - 40} more in receipt.json")
        lines.append("")
    (OUT / "llms.txt").write_text("\n".join(lines))

    md = [f"# {receipt['island']} — Receipt", "", "| Field | Value |", "|---|---|",
          f"| Commit | `{commit}` |", f"| Files | {receipt['file_count']} |", f"| Bytes | {total:,} |",
          f"| Ledger SHA-256 | `{receipt['ledger_sha256']}` |", f"| Flagged files | {len(flagged)} (unresolved merge conflicts) |", "", "| Topic | Files | Landmark |", "|---|---:|---|"]
    md += [f"| {t['title']} | {t['count']} | `{t['landmark']}` |" for t in topic_list]
    md += ["", "Regenerate with `python3 scripts/build-island-receipt.py`. The ledger hash covers every file's sha256 and path in sorted order, so any change to any file changes it.", ""]
    (OUT / "RECEIPT.md").write_text("\n".join(md))
    print(f"receipted {receipt['file_count']} files across {len(topic_list)} topics; ledger {receipt['ledger_sha256'][:16]}…")


if __name__ == "__main__":
    main()
