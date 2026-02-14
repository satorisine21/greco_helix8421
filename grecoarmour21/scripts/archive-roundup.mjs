#!/usr/bin/env node

import fs from "node:fs";
import path from "node:path";
import process from "node:process";
import crypto from "node:crypto";
import { Pool } from "pg";

const MEDIA_EXTENSIONS = new Set([
  ".jpg",
  ".jpeg",
  ".png",
  ".heic",
  ".webp",
  ".tif",
  ".tiff",
  ".pdf",
]);

const DEFAULT_ROOTS = [
  "C:\\Users\\Sator\\OneDrive\\Imports\\assuranceairmt@gmail.com - Google Drive",
  "C:\\Users\\Sator\\OneDrive\\Pictures",
  "E:\\HPSCANS",
];

function parseArgs(argv) {
  const args = {
    roots: DEFAULT_ROOTS,
    outdir: path.resolve(process.cwd(), "..", "archive_roundups"),
    profile: `archive_ibm_${new Date().toISOString().slice(0, 10)}`,
    dbUrl: process.env.DATABASE_URL ?? "",
    mode: "all",
    hash: false,
  };

  for (let i = 2; i < argv.length; i += 1) {
    const token = argv[i];
    if (token === "--roots" && argv[i + 1]) {
      args.roots = argv[i + 1]
        .split(/[;,]/)
        .map((x) => x.trim())
        .filter(Boolean);
      i += 1;
    } else if (token === "--outdir" && argv[i + 1]) {
      args.outdir = path.resolve(argv[i + 1]);
      i += 1;
    } else if (token === "--profile" && argv[i + 1]) {
      args.profile = argv[i + 1].trim();
      i += 1;
    } else if (token === "--db-url" && argv[i + 1]) {
      args.dbUrl = argv[i + 1].trim();
      i += 1;
    } else if (token === "--mode" && argv[i + 1]) {
      args.mode = argv[i + 1].trim().toLowerCase();
      i += 1;
    } else if (token === "--hash") {
      args.hash = true;
    }
  }

  return args;
}

function detectKind(fullPath, fileName, ext) {
  const p = fullPath.toLowerCase();
  const n = fileName.toLowerCase();

  if (
    ext === ".pdf" &&
    (n.includes("scan") ||
      n.includes("scanner") ||
      n.includes("hp") ||
      p.includes("hpscans") ||
      p.includes("office lens") ||
      p.includes("scans"))
  ) {
    return { sourceKind: "scanner_pdf", platformHint: "hp_or_library_scan" };
  }

  if (
    [".jpg", ".jpeg", ".png", ".heic", ".webp"].includes(ext) &&
    (n.startsWith("img_") ||
      n.startsWith("pxl_") ||
      p.includes("camera roll") ||
      p.includes("screenshots") ||
      p.includes("dcim") ||
      p.includes("android"))
  ) {
    return { sourceKind: "android_photo", platformHint: "android_phone" };
  }

  return { sourceKind: "media_other", platformHint: "unknown" };
}

async function* walkFiles(rootDir) {
  const stack = [rootDir];
  while (stack.length > 0) {
    const dir = stack.pop();
    if (!dir) continue;
    let entries;
    try {
      entries = await fs.promises.readdir(dir, { withFileTypes: true });
    } catch {
      continue;
    }
    for (const entry of entries) {
      const fullPath = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        stack.push(fullPath);
      } else if (entry.isFile()) {
        yield fullPath;
      }
    }
  }
}

function escapeCsv(value) {
  const v = String(value ?? "");
  if (v.includes(",") || v.includes('"') || v.includes("\n")) {
    return `"${v.replaceAll('"', '""')}"`;
  }
  return v;
}

function toCsvRow(row) {
  return [
    row.profile,
    row.rootPath,
    row.fullPath,
    row.directoryPath,
    row.fileName,
    row.extension,
    row.bytes,
    row.modifiedAt,
    row.sha256Hash ?? "",
    row.sourceKind,
    row.platformHint,
  ]
    .map(escapeCsv)
    .join(",");
}

function shouldKeepByMode(mode, sourceKind) {
  if (mode === "scanner") return sourceKind === "scanner_pdf";
  if (mode === "android") return sourceKind === "android_photo";
  return true;
}

async function sha256ForFile(filePath) {
  const hash = crypto.createHash("sha256");
  const stream = fs.createReadStream(filePath);
  await new Promise((resolve, reject) => {
    stream.on("data", (chunk) => hash.update(chunk));
    stream.on("error", reject);
    stream.on("end", resolve);
  });
  return hash.digest("hex");
}

async function scan(args) {
  await fs.promises.mkdir(args.outdir, { recursive: true });
  const stamp = new Date().toISOString().replaceAll(":", "-");
  const csvPath = path.join(args.outdir, `${args.profile}_${stamp}.csv`);
  const jsonPath = path.join(args.outdir, `${args.profile}_${stamp}.summary.json`);

  const out = fs.createWriteStream(csvPath, { encoding: "utf8" });
  out.write(
    "profile,root_path,full_path,directory_path,file_name,extension,bytes,modified_at,sha256_hash,source_kind,platform_hint\n",
  );

  const rows = [];
  const counters = {
    scannedFiles: 0,
    writtenRows: 0,
    scannerPdf: 0,
    androidPhoto: 0,
    mediaOther: 0,
    hashedRows: 0,
  };

  for (const rootPath of args.roots) {
    if (!fs.existsSync(rootPath)) continue;
    for await (const fullPath of walkFiles(rootPath)) {
      counters.scannedFiles += 1;
      const ext = path.extname(fullPath).toLowerCase();
      if (!MEDIA_EXTENSIONS.has(ext)) continue;
      let stat;
      try {
        stat = await fs.promises.stat(fullPath);
      } catch {
        continue;
      }
      const fileName = path.basename(fullPath);
      const directoryPath = path.dirname(fullPath);
      const { sourceKind, platformHint } = detectKind(fullPath, fileName, ext);
      if (!shouldKeepByMode(args.mode, sourceKind)) continue;

      if (sourceKind === "scanner_pdf") counters.scannerPdf += 1;
      else if (sourceKind === "android_photo") counters.androidPhoto += 1;
      else counters.mediaOther += 1;

      const row = {
        profile: args.profile,
        rootPath,
        fullPath,
        directoryPath,
        fileName,
        extension: ext,
        bytes: stat.size,
        modifiedAt: stat.mtime.toISOString(),
        sha256Hash: "",
        sourceKind,
        platformHint,
      };
      if (args.hash) {
        try {
          row.sha256Hash = await sha256ForFile(fullPath);
          counters.hashedRows += 1;
        } catch {
          row.sha256Hash = "";
        }
      }
      rows.push(row);
      out.write(`${toCsvRow(row)}\n`);
      counters.writtenRows += 1;
    }
  }

  await new Promise((resolve) => out.end(resolve));

  const summary = {
    generatedAt: new Date().toISOString(),
    profile: args.profile,
    roots: args.roots,
    ...counters,
    mode: args.mode,
    hashEnabled: args.hash,
    csvPath,
  };
  await fs.promises.writeFile(jsonPath, JSON.stringify(summary, null, 2), "utf8");

  let duplicatesPath = "";
  if (args.hash) {
    const groups = new Map();
    for (const row of rows) {
      if (!row.sha256Hash) continue;
      const list = groups.get(row.sha256Hash) ?? [];
      list.push(row);
      groups.set(row.sha256Hash, list);
    }
    const duplicates = [...groups.entries()].filter(([, list]) => list.length > 1);
    const dedupeCsvPath = path.join(args.outdir, `${args.profile}_${stamp}.duplicates.csv`);
    const dedupeOut = fs.createWriteStream(dedupeCsvPath, { encoding: "utf8" });
    dedupeOut.write("sha256_hash,duplicate_count,full_path\n");
    for (const [hash, list] of duplicates) {
      for (const item of list) {
        dedupeOut.write(`${escapeCsv(hash)},${list.length},${escapeCsv(item.fullPath)}\n`);
      }
    }
    await new Promise((resolve) => dedupeOut.end(resolve));
    duplicatesPath = dedupeCsvPath;
    summary.duplicateHashGroups = duplicates.length;
    summary.duplicateFiles = duplicates.reduce((acc, [, list]) => acc + list.length, 0);
    summary.duplicatesCsvPath = dedupeCsvPath;
    await fs.promises.writeFile(jsonPath, JSON.stringify(summary, null, 2), "utf8");
  }

  return { rows, summary, csvPath, jsonPath, duplicatesPath };
}

async function ingestRows(dbUrl, rows) {
  const pool = new Pool({ connectionString: dbUrl });
  try {
    await pool.query(`
      create table if not exists public.archive_media_inventory (
        id bigserial primary key,
        collected_at timestamptz not null default now(),
        profile text not null,
        root_path text not null,
        full_path text not null unique,
        directory_path text not null,
        file_name text not null,
        extension text not null,
        bytes bigint not null,
        modified_at timestamptz,
        sha256_hash text,
        source_kind text not null,
        platform_hint text not null
      )
    `);

      const batchSize = 200;
    for (let i = 0; i < rows.length; i += batchSize) {
      const chunk = rows.slice(i, i + batchSize);
      const values = [];
      const params = [];
      for (let j = 0; j < chunk.length; j += 1) {
        const r = chunk[j];
        const base = j * 11;
        values.push(
          `($${base + 1},$${base + 2},$${base + 3},$${base + 4},$${base + 5},$${base + 6},$${base + 7},$${base + 8},$${base + 9},$${base + 10},$${base + 11})`,
        );
        params.push(
          r.profile,
          r.rootPath,
          r.fullPath,
          r.directoryPath,
          r.fileName,
          r.extension,
          r.bytes,
          r.modifiedAt,
          r.sha256Hash || null,
          r.sourceKind,
          r.platformHint,
        );
      }
      await pool.query(
        `
        insert into public.archive_media_inventory
          (profile, root_path, full_path, directory_path, file_name, extension, bytes, modified_at, sha256_hash, source_kind, platform_hint)
        values ${values.join(",")}
        on conflict (full_path) do update set
          profile = excluded.profile,
          root_path = excluded.root_path,
          directory_path = excluded.directory_path,
          file_name = excluded.file_name,
          extension = excluded.extension,
          bytes = excluded.bytes,
          modified_at = excluded.modified_at,
          sha256_hash = excluded.sha256_hash,
          source_kind = excluded.source_kind,
          platform_hint = excluded.platform_hint,
          collected_at = now()
        `,
        params,
      );
    }
  } finally {
    await pool.end();
  }
}

async function main() {
  const args = parseArgs(process.argv);
  const { rows, summary, csvPath, jsonPath, duplicatesPath } = await scan(args);
  console.log(`Roundup CSV: ${csvPath}`);
  console.log(`Summary JSON: ${jsonPath}`);
  if (duplicatesPath) console.log(`Duplicates CSV: ${duplicatesPath}`);
  console.log(
    `Rows: ${summary.writtenRows} | scanner_pdf: ${summary.scannerPdf} | android_photo: ${summary.androidPhoto} | media_other: ${summary.mediaOther} | hashed: ${summary.hashedRows}`,
  );

  if (args.dbUrl) {
    await ingestRows(args.dbUrl, rows);
    console.log("Ingested rows into public.archive_media_inventory");
  } else {
    console.log("No DB URL supplied. Skipped database ingest.");
  }
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
