import { Pool } from "pg";

export type GrecoResult = {
  ok: boolean;
  message: string;
  rows?: unknown[];
  count?: number;
  usage?: string[];
};

function parsePayload(raw: string) {
  const trimmed = raw.trim();
  if (!trimmed) return { text: "" };

  const tokens = trimmed.split(/\s+/);
  const keyed = tokens.every((token) => token.includes("="));
  if (!keyed) return { text: trimmed };

  const payload: Record<string, string | number> = {};
  for (const token of tokens) {
    const [key, ...rest] = token.split("=");
    const value = rest.join("=");
    if (!key || !value) continue;
    payload[key] = Number.isNaN(Number(value)) ? value : Number(value);
  }
  return payload;
}

function usage(): string[] {
  return [
    "vertical store <channel> <plain text | key=value ...>",
    "horizontal store <channel> <plain text | key=value ...>",
    "vertical read <channel|all> [limit N]",
    "horizontal read <channel|all> [limit N]",
    "help",
  ];
}

export async function runGrecoCommand(
  command: string,
  pool: Pool,
): Promise<GrecoResult> {
  const raw = command.trim();
  if (!raw) {
    return { ok: false, message: "Empty command.", usage: usage() };
  }

  if (/^(help|\?)$/i.test(raw)) {
    return { ok: true, message: "Greco command help.", usage: usage() };
  }

  const parts = raw.split(/\s+/);
  if (parts.length < 3) {
    return {
      ok: false,
      message: "Need at least axis + action + channel.",
      usage: usage(),
    };
  }

  const axisToken = parts[0].toLowerCase();
  const actionToken = parts[1].toLowerCase();
  const axis =
    axisToken === "vertical" || axisToken === "v"
      ? "vertical"
      : axisToken === "horizontal" || axisToken === "h"
        ? "horizontal"
        : null;

  if (!axis) {
    return { ok: false, message: "Axis must be vertical|horizontal.", usage: usage() };
  }

  const action =
    actionToken === "store" ||
    actionToken === "save" ||
    actionToken === "write" ||
    actionToken === "add"
      ? "store"
      : actionToken === "read" || actionToken === "show" || actionToken === "list"
        ? "read"
        : null;

  if (!action) {
    return { ok: false, message: "Action must be store|read.", usage: usage() };
  }

  const channel = parts[2].toLowerCase();
  if (action === "store") {
    const payloadText = parts.slice(3).join(" ");
    const payload = parsePayload(payloadText);
    const insert = await pool.query(
      `insert into public.greco_entries (axis, channel, payload, source_command)
       values ($1, $2, $3::jsonb, $4)
       returning id, created_at, axis, channel, payload`,
      [axis, channel, JSON.stringify(payload), raw],
    );
    return {
      ok: true,
      message: `Stored ${axis} entry in channel '${channel}'.`,
      rows: insert.rows,
      count: 1,
    };
  }

  let limit = 20;
  const limitIndex = parts.findIndex((p) => p.toLowerCase() === "limit");
  if (limitIndex >= 0 && parts[limitIndex + 1]) {
    const parsed = Number(parts[limitIndex + 1]);
    if (!Number.isNaN(parsed) && parsed > 0) limit = Math.min(parsed, 200);
  }

  const read = await pool.query(
    `select id, created_at, axis, channel, payload
     from public.greco_entries
     where axis = $1
       and ($2 = 'all' or channel = $2)
     order by created_at desc
     limit $3`,
    [axis, channel, limit],
  );

  return {
    ok: true,
    message: `Read ${read.rowCount} ${axis} entries from '${channel}'.`,
    rows: read.rows,
    count: read.rowCount ?? 0,
  };
}
