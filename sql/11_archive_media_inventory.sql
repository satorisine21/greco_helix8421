-- 11_archive_media_inventory.sql
-- Archive inventory table for local Postgres or Supabase.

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
);

create index if not exists archive_media_inventory_profile_idx
  on public.archive_media_inventory (profile, collected_at desc);

create index if not exists archive_media_inventory_kind_idx
  on public.archive_media_inventory (source_kind);

create index if not exists archive_media_inventory_sha_idx
  on public.archive_media_inventory (sha256_hash);
