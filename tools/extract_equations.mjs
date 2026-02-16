// Node-only (no deps). Extracts equation-like lines/blocks from docs/10_master_equations.md
// Outputs:
//   - docs/equations.index.json  (primary, machine-readable)
//   - docs/equations.index.md    (secondary, human-readable)
// Usage:
//   node tools/extract_equations.mjs
//
// Notes:
// - Designed for "docs are authority": reads docs/10_master_equations.md only.
// - Heuristics intentionally conservative: captures "equation-looking" lines and labeled formulas.
// - Works from any working directory (anchors to repo root via script location).

import { readFileSync, writeFileSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import crypto from "node:crypto";

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

// Repo root is one directory above tools/
const ROOT = join(__dirname, "..");
const DOCS = join(ROOT, "docs");
const INPUT = join(DOCS, "10_master_equations.md");
const OUT_JSON = join(DOCS, "equations.index.json");
const OUT_MD = join(DOCS, "equations.index.md");

// ---------- Guardrails ----------
if (!existsSync(DOCS)) {
  throw new Error(`docs/ folder not found at: ${DOCS}`);
}
if (!existsSync(INPUT)) {
  throw new Error(`Required input not found: ${INPUT}`);
}

// ---------- Helpers ----------
function sha256Hex(s) {
  return crypto.createHash("sha256").update(s, "utf8").digest("hex");
}

function isFence(line) {
  return /^\s*```/.test(line);
}

function isHeading(line) {
  return /^\s{0,3}#{1,6}\s+/.test(line);
}

function headingLevel(line) {
  const m = line.match(/^\s{0,3}(#{1,6})\s+/);
  return m ? m[1].length : 0;
}

function headingText(line) {
  return line.replace(/^\s{0,3}#{1,6}\s+/, "").trim();
}

function isEquationLike(line) {
  const s = line.trim();
  if (!s) return false;

  // Skip comment-ish / separators
  if (/^[-_]{3,}$/.test(s)) return false;

  // Must contain something equation-ish
  if (!/[=≤≥→⇔≈∝]/.test(s)) return false;

  // Avoid obvious prose lines that just contain symbols in text.
  const startsMathy = /^[A-Za-zΔσπΣ⟨⟩∀∇HCRPUDTCAJL0-9]/.test(s);
  const hasParenEq = /\(.+\)\s*[=≤≥→⇔≈∝]/.test(s);
  const hasVector = /[⟨⟩]/.test(s);
  const hasSpacedEq = /\s[=≤≥→⇔≈∝]\s/.test(s);

  return startsMathy || hasParenEq || hasVector || hasSpacedEq;
}

function normalizeChunk(text) {
  // Trim leading whitespace and trailing blank lines; preserve internal spacing
  return text.replace(/^\s+/, "").replace(/\s+$/, "");
}

function mkId(n) {
  return `EQ-${String(n).padStart(4, "0")}`;
}

function isLabelLine(line) {
  const s = line.trim();
  if (!s) return false;
  // Label-like: "Something:" (not a heading)
  return /^[A-Za-z0-9ΔσπΣ⟨⟩∀∇HCRPUDTCAJL][^#]*:\s*$/.test(s);
}

// ---------- Parse ----------
const raw = readFileSync(INPUT, "utf8");
const fileHash = sha256Hex(raw);
const lines = raw.split(/\r?\n/);

let inCodeFence = false;

const ctx = {
  h1: null,
  h2: null,
  h3: null,
  h4: null
};

const items = [];
let eqCounter = 0;

function addItem({ kind, text, lineStart, lineEnd }) {
  eqCounter += 1;
  const id = mkId(eqCounter);

  const contextPath = [ctx.h1, ctx.h2, ctx.h3, ctx.h4].filter(Boolean).join(" > ") || "UNSCOPED";

  items.push({
    id,
    kind,
    context: {
      h1: ctx.h1,
      h2: ctx.h2,
      h3: ctx.h3,
      h4: ctx.h4,
      path: contextPath
    },
    text: normalizeChunk(text),
    location: {
      file: "docs/10_master_equations.md",
      line_start: lineStart,
      line_end: lineEnd
    },
    hash: sha256Hex(text)
  });
}

for (let i = 0; i < lines.length; i++) {
  const line = lines[i];

  if (isFence(line)) {
    inCodeFence = !inCodeFence;
    continue;
  }
  if (inCodeFence) continue;

  if (isHeading(line)) {
    const lvl = headingLevel(line);
    const txt = headingText(line);

    if (lvl === 1) {
      ctx.h1 = txt;
      ctx.h2 = null;
      ctx.h3 = null;
      ctx.h4 = null;
    } else if (lvl === 2) {
      ctx.h2 = txt;
      ctx.h3 = null;
      ctx.h4 = null;
    } else if (lvl === 3) {
      ctx.h3 = txt;
      ctx.h4 = null;
    } else {
      ctx.h4 = txt;
    }
    continue;
  }

  if (isLabelLine(line)) {
    const next = lines[i + 1] ?? "";
    if (isEquationLike(next)) {
      addItem({
        kind: "label+line",
        text: `${line.trim()}\n${next.trim()}`,
        lineStart: i + 1,
        lineEnd: i + 2
      });
      i += 1;
      continue;
    }
  }

  if (!isEquationLike(line)) {
    continue;
  }

  const block = [line.trim()];
  let j = i + 1;

  while (j < lines.length && block.length < 5) {
    const lj = lines[j];

    if (isFence(lj) || isHeading(lj)) break;

    const tj = lj.trim();
    if (!tj) {
      const nextNonEmpty = lines[j + 1]?.trim() ?? "";
      if (nextNonEmpty && isEquationLike(nextNonEmpty)) {
        block.push("");
        j += 1;
        continue;
      }
      break;
    }

    if (!isEquationLike(lj)) break;

    block.push(tj);
    j += 1;
  }

  if (block.length >= 2) {
    const nonBlankLines = block.filter(Boolean).length;
    addItem({
      kind: "block",
      text: block.join("\n"),
      lineStart: i + 1,
      lineEnd: i + nonBlankLines
    });
    i = i + block.length - 1;
  } else {
    addItem({
      kind: "line",
      text: line.trim(),
      lineStart: i + 1,
      lineEnd: i + 1
    });
  }
}

// ---------- Output ----------
const out = {
  build: {
    build_id: new Date().toISOString(),
    generator: "tools/extract_equations.mjs",
    repo_root: ROOT,
    input_file: "docs/10_master_equations.md",
    input_sha256: fileHash,
    rules: [
      "Ignore fenced code blocks",
      "Track headings for context",
      "Extract equation-like lines and small equation blocks",
      "Prefer conservative capture over noisy capture"
    ]
  },
  stats: {
    total_items: items.length
  },
  items
};

writeFileSync(OUT_JSON, `${JSON.stringify(out, null, 2)}\n`, "utf8");

let md = "";
md += "# equations.index.md (autogenerated)\n\n";
md += `- Source: \`${out.build.input_file}\`\n`;
md += `- Source SHA256: \`${out.build.input_sha256}\`\n`;
md += `- Total extracted items: **${out.stats.total_items}**\n`;
md += `- Generated: ${out.build.build_id}\n\n`;
md += "---\n\n";

for (const item of items) {
  md += `## ${item.id} — ${item.kind}\n\n`;
  md += `- Context: ${item.context.path}\n`;
  md += `- Location: ${item.location.file}:${item.location.line_start}`;
  if (item.location.line_end !== item.location.line_start) {
    md += `-${item.location.line_end}`;
  }
  md += "\n";
  md += `- Hash: \`${item.hash}\`\n\n`;
  md += "```text\n";
  md += `${item.text}\n`;
  md += "```\n\n";
}

writeFileSync(OUT_MD, md, "utf8");

console.log(`Wrote: ${OUT_JSON}`);
console.log(`Wrote: ${OUT_MD}`);
