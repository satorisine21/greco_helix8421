import { Pool } from "pg";

declare global {
  // eslint-disable-next-line no-var
  var __grecoPool: Pool | undefined;
}

function createPool() {
  const connectionString =
    process.env.DATABASE_URL ??
    "postgresql://greco:greco@localhost:5432/greco_lab";

  return new Pool({ connectionString });
}

export function getPool() {
  if (!global.__grecoPool) {
    global.__grecoPool = createPool();
  }
  return global.__grecoPool;
}

