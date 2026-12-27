-- RememberEd accounts (email and password). Run once in the SQL editor of the Supabase project.
-- One row for each account: the student's progress, without the uploaded file, its pictures or the words of its pages.
-- schema.sql is the older plan and is not needed for this.

create table public.saves (
  user_id uuid primary key default auth.uid() references auth.users(id) on delete cascade,
  data    jsonb not null check (octet_length(data::text) < 3000000),
  rev     integer not null default 1            -- goes up by one with each save, so two computers can't write over each other
);

-- Every student sees and changes only their own row. Visitors without a login see nothing.
alter table public.saves enable row level security;
revoke all on public.saves from anon, authenticated;
grant select, insert, update on public.saves to authenticated;
create policy own_save on public.saves for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

-- "Delete my account" in Settings: removes the student's own email and, with it, their row.
create function public.delete_me() returns void
language sql security definer set search_path = ''
as $$ delete from auth.users where id = (select auth.uid()) $$;
revoke all on function public.delete_me() from public, anon;
grant execute on function public.delete_me() to authenticated;
