-- 10_greco_lab.sql
-- Data model for the GRE/Greco command testing ground.

create table if not exists public.greco_entries (
  id bigserial primary key,
  created_at timestamptz not null default now(),
  axis text not null check (axis in ('vertical', 'horizontal')),
  channel text not null,
  payload jsonb not null default '{}'::jsonb,
  source_command text not null
);

create index if not exists greco_entries_created_at_idx
  on public.greco_entries (created_at desc);

create index if not exists greco_entries_axis_channel_idx
  on public.greco_entries (axis, channel);

