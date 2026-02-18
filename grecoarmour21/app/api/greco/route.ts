import { NextRequest, NextResponse } from "next/server";
import { getPool } from "@/lib/db";
import { runGrecoCommand } from "@/lib/grecoCommand";

export const runtime = "nodejs";

export async function POST(request: NextRequest) {
  try {
    const body = (await request.json()) as { command?: string };
    const command = body?.command ?? "";
    const result = await runGrecoCommand(command, getPool());
    return NextResponse.json(result, { status: result.ok ? 200 : 400 });
  } catch (error) {
    const message =
      error instanceof Error ? error.message : "Unknown Greco API error.";
    return NextResponse.json(
      { ok: false, message, usage: ["help"] },
      { status: 500 },
    );
  }
}

