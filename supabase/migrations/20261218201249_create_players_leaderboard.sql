create table public.players (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  score integer not null check (score >= 0),
  created_at timestamptz not null default now()
);

alter table public.players enable row level security;

create policy "Anyone can read leaderboard"
on public.players
for select
to anon, authenticated
using (true);

create policy "Anyone can submit scores"
on public.players
for insert
to anon, authenticated
with check (
  length(trim(name)) > 0
  and score >= 0
);
