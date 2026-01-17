-- 01_schema.sql
-- Minimal schema for the "Could I Be Satoshi?" radar app

create extension if not exists pgcrypto;

create table if not exists public.submissions (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  name text not null,
  cryptography int not null check (cryptography between 0 and 10),
  coding int not null check (coding between 0 and 10),
  vision int not null check (vision between 0 and 10),
  impact int not null check (impact between 0 and 10),
  credibility int not null check (credibility between 0 and 10)
);

create index if not exists submissions_created_at_idx on public.submissions(created_at);
create index if not exists submissions_name_idx on public.submissions(name);
