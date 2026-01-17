-- 03_rls_policies.sql
-- Pick ONE approach.
-- Approach A (fast testing): disable RLS (NOT recommended for production)
-- Approach B (recommended): keep RLS on + allow read/insert for anon.

-- =========================
-- Approach A: fast testing
-- =========================
-- alter table public.submissions disable row level security;

-- =========================
-- Approach B: basic public read/insert
-- =========================
alter table public.submissions enable row level security;

drop policy if exists "submissions_select_public" on public.submissions;
create policy "submissions_select_public"
on public.submissions
for select
to anon, authenticated
using (true);

drop policy if exists "submissions_insert_public" on public.submissions;
create policy "submissions_insert_public"
on public.submissions
for insert
to anon, authenticated
with check (true);

-- Optional hardening ideas (not enabled here):
-- 1) Require authenticated users only (remove anon from policies)
-- 2) Add rate limiting via edge functions
-- 3) Add a unique constraint on (name) or on (user_id) once auth exists
