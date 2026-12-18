create table public.todos (
  id uuid primary key default gen_random_uuid(),
  title text not null
);

alter table public.todos enable row level security;

create policy "Anyone can read todos"
on public.todos
for select
to anon, authenticated
using (true);

insert into public.todos (title)
values ('Supabase connection test successful');
