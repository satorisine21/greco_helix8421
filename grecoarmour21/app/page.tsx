"use client";

import { useState } from "react";

type ApiResult = {
  ok: boolean;
  message: string;
  rows?: unknown[];
  count?: number;
  usage?: string[];
};

const starters = [
  "vertical store notes idea=clean plain-language parser",
  "horizontal store memory text=fast side-by-side retrieval",
  "vertical read all limit 10",
  "horizontal read all limit 10",
  "help",
];

export default function Home() {
  const [command, setCommand] = useState(starters[0]);
  const [result, setResult] = useState<ApiResult | null>(null);
  const [pending, setPending] = useState(false);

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
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <main className="mx-auto max-w-5xl px-6 py-10">
        <h1 className="text-3xl font-bold">GRECO Lab</h1>
        <p className="mt-2 text-slate-300">
          Plain-language command testing ground with vertical/horizontal storage.
        </p>

        <div className="mt-6 rounded-xl border border-slate-800 bg-slate-900/70 p-4">
          <label htmlFor="command" className="text-sm text-slate-300">
            Command
          </label>
          <textarea
            id="command"
            className="mt-2 h-24 w-full rounded-lg border border-slate-700 bg-slate-950 p-3 font-mono text-sm"
            value={command}
            onChange={(event) => setCommand(event.target.value)}
          />
          <div className="mt-3 flex gap-2">
            <button
              type="button"
              className="rounded-md bg-emerald-500 px-4 py-2 text-sm font-semibold text-slate-950 disabled:opacity-50"
              onClick={runCommand}
              disabled={pending}
            >
              {pending ? "Running..." : "Run command"}
            </button>
            {starters.map((item) => (
              <button
                key={item}
                type="button"
                className="rounded-md border border-slate-700 px-3 py-2 text-xs text-slate-300"
                onClick={() => setCommand(item)}
              >
                Use: {item}
              </button>
            ))}
          </div>
        </div>

        <div className="mt-6 rounded-xl border border-slate-800 bg-slate-900/70 p-4">
          <h2 className="text-lg font-semibold">Result</h2>
          <pre className="mt-3 overflow-auto rounded-lg bg-black/50 p-3 text-xs text-slate-200">
            {JSON.stringify(result, null, 2)}
          </pre>
        </div>
      </main>
    </div>
  );
}
