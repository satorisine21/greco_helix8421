"use client";

import { useEffect, useState } from "react";

type ApiResult = {
  ok: boolean;
  message: string;
  rows?: unknown[];
  count?: number;
  usage?: string[];
};

type MaterialItem = {
  path: string;
  modified_at: string;
  bytes: string;
};

type MaterialSummary = {
  generated_at: string;
  metrics: {
    finishup_rows: number;
    commit: number;
    reloop: number;
    reject: number;
    ibm_archive_rows: number;
    canonical_rows: number;
  };
  latest_material_changes: MaterialItem[];
};

const starters = [
  "help",
  "vertical store notes idea=loop_sync material=latest",
  "vertical read all limit 5",
  "horizontal read all limit 5",
];

export default function Home() {
  const [command, setCommand] = useState(starters[0]);
  const [result, setResult] = useState<ApiResult | null>(null);
  const [pending, setPending] = useState(false);
  const [material, setMaterial] = useState<MaterialSummary | null>(null);
  const [materialError, setMaterialError] = useState<string | null>(null);

  useEffect(() => {
    async function loadMaterial() {
      try {
        const response = await fetch("/briefs/recent_repo_summary.json", { cache: "no-store" });
        if (!response.ok) {
          throw new Error(`Failed loading material summary (${response.status}).`);
        }
        const data = (await response.json()) as MaterialSummary;
        setMaterial(data);
      } catch (error) {
        const message =
          error instanceof Error ? error.message : "Unknown summary load error.";
        setMaterialError(message);
      }
    }
    loadMaterial();
  }, []);

  async function runCommand() {
    setPending(true);
    setResult(null);
    try {
      const response = await fetch("/api/greco", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ command }),
      });
      const data = (await response.json()) as ApiResult;
      setResult(data);
    } catch (error) {
      const message =
        error instanceof Error ? error.message : "Unknown request error.";
      setResult({ ok: false, message });
    } finally {
      setPending(false);
    }
  }

  return (
    <main className="min-h-screen bg-zinc-950 px-6 py-10 text-zinc-100 md:px-12">
      <section className="mx-auto grid w-full max-w-6xl gap-6 lg:grid-cols-2">
        <article className="rounded-xl border border-zinc-800 bg-zinc-900 p-6">
          <h1 className="text-2xl font-semibold tracking-tight">Greco Material Loop Console</h1>
          <p className="mt-2 text-sm text-zinc-300">
            Run command loops and verify latest material sync from consolidated sources.
          </p>

          <label className="mt-5 block text-sm font-medium text-zinc-300" htmlFor="cmd">
            Command
          </label>
          <textarea
            id="cmd"
            className="mt-2 min-h-28 w-full rounded-md border border-zinc-700 bg-zinc-950 p-3 text-sm text-zinc-100"
            value={command}
            onChange={(event) => setCommand(event.target.value)}
          />

          <div className="mt-3 flex flex-wrap gap-2">
            {starters.map((seed) => (
              <button
                key={seed}
                type="button"
                className="rounded-md border border-zinc-700 px-3 py-1 text-xs text-zinc-200 hover:bg-zinc-800"
                onClick={() => setCommand(seed)}
              >
                {seed}
              </button>
            ))}
          </div>

          <button
            type="button"
            className="mt-4 rounded-md bg-emerald-500 px-4 py-2 text-sm font-semibold text-zinc-950 disabled:opacity-50"
            onClick={runCommand}
            disabled={pending}
          >
            {pending ? "Running..." : "Run"}
          </button>

          <pre className="mt-4 overflow-auto rounded-md border border-zinc-700 bg-zinc-950 p-3 text-xs leading-5">
            {result ? JSON.stringify(result, null, 2) : "No command run yet."}
          </pre>
        </article>

        <article className="rounded-xl border border-zinc-800 bg-zinc-900 p-6">
          <h2 className="text-xl font-semibold">Latest Material Snapshot</h2>
          <p className="mt-2 text-sm text-zinc-300">
            Synced from `reports/recent_repo_summary.json` into this repo&apos;s public briefs folder.
          </p>

          {materialError ? (
            <p className="mt-4 rounded-md border border-rose-700 bg-rose-950/40 p-3 text-sm text-rose-200">
              {materialError}
            </p>
          ) : null}

          {material ? (
            <>
              <div className="mt-4 grid grid-cols-2 gap-2 text-sm">
                <p>Generated</p>
                <p className="text-zinc-300">{material.generated_at}</p>
                <p>Commit / Reloop / Reject</p>
                <p className="text-zinc-300">
                  {material.metrics.commit} / {material.metrics.reloop} / {material.metrics.reject}
                </p>
                <p>IBM / Canonical Rows</p>
                <p className="text-zinc-300">
                  {material.metrics.ibm_archive_rows} / {material.metrics.canonical_rows}
                </p>
              </div>

              <ol className="mt-4 space-y-2 text-xs text-zinc-300">
                {material.latest_material_changes.slice(0, 8).map((item) => (
                  <li key={`${item.path}-${item.modified_at}`} className="rounded-md border border-zinc-800 p-2">
                    <p className="break-all font-medium text-zinc-100">{item.path}</p>
                    <p>modified={item.modified_at}</p>
                    <p>bytes={item.bytes}</p>
                  </li>
                ))}
              </ol>
            </>
          ) : (
            <p className="mt-4 text-sm text-zinc-400">Loading summary...</p>
          )}

          <div className="mt-5 flex flex-wrap gap-3 text-sm">
            <a className="underline" href="/briefs/recent_repo_summary.md" target="_blank" rel="noreferrer">
              Open summary markdown
            </a>
            <a className="underline" href="/briefs/recent_repo_summary.json" target="_blank" rel="noreferrer">
              Open summary json
            </a>
          </div>
        </article>
      </section>
    </main>
  );
}
