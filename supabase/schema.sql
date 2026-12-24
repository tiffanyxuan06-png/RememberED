-- RememberEd schema for Supabase (Postgres). Not applied to any project yet.
-- Demo phase: turn on "Anonymous sign-ins"; no login screen is needed.

create table public.cases (
  id     text primary key,
  title  text not null,
  subject text not null
);
insert into public.cases values ('mei-merge', 'Mei disappeared', 'data wrangling');

create table public.participants (
  id           uuid primary key default auth.uid() references auth.users(id) on delete cascade,
  consent_at   timestamptz,               -- set when the tester agrees to share data
  created_at   timestamptz not null default now()
);

create table public.case_progress (
  user_id      uuid not null default auth.uid() references public.participants(id) on delete cascade,
  case_id      text not null references public.cases(id),
  step         text not null default 'map',
  confidence   smallint check (confidence between 1 and 5),
  explain_ok   boolean not null default false,
  apply_ok     boolean not null default false,
  remember_ok  boolean not null default false,
  applied_at   timestamptz,               -- first successful transfer
  review_due_at timestamptz,              -- applied_at + 3 days, set by the app
  updated_at   timestamptz not null default now(),
  primary key (user_id, case_id)
);

create table public.attempts (
  id           bigint generated always as identity primary key,
  user_id      uuid not null default auth.uid() references public.participants(id) on delete cascade,
  case_id      text not null references public.cases(id),
  stage        text not null check (stage in ('teach','apply','remember')),
  how          text not null check (how in ('inner','left','right','outer')),
  match_key    text,
  table_order  text,                      -- e.g. loans.books
  correct      boolean not null,
  key_points   smallint check (key_points between 0 and 3),
  explanation  text check (char_length(explanation) <= 2000),
  created_at   timestamptz not null default now()
);

create table public.events (
  id           bigint generated always as identity primary key,
  user_id      uuid not null default auth.uid() references public.participants(id) on delete cascade,
  case_id      text not null references public.cases(id),
  type         text not null,             -- precheck0, guess, question, diagnosis, confidence ...
  value        jsonb,
  created_at   timestamptz not null default now()
);

create table public.test_answers (
  user_id      uuid not null default auth.uid() references public.participants(id) on delete cascade,
  case_id      text not null references public.cases(id),
  phase        text not null check (phase in ('pre','post')),
  question_no  smallint not null check (question_no > 0),
  answer       text not null check (char_length(answer) <= 2000),
  is_correct   boolean,                   -- marked by a person afterwards
  created_at   timestamptz not null default now(),
  primary key (user_id, case_id, phase, question_no)
);

create table public.stuck_reports (
  user_id      uuid not null default auth.uid() references public.participants(id) on delete cascade,
  case_id      text not null references public.cases(id),
  topic        text not null check (topic in ('default_merge','match_key','left_right')),
  created_at   timestamptz not null default now(),
  primary key (user_id, case_id, topic)
);

create index on public.attempts (user_id, case_id);
create index on public.events (user_id, case_id);

-- Access: every visitor only sees their own rows.
alter table public.cases         enable row level security;
alter table public.participants  enable row level security;
alter table public.case_progress enable row level security;
alter table public.attempts      enable row level security;
alter table public.events        enable row level security;
alter table public.test_answers  enable row level security;
alter table public.stuck_reports enable row level security;

revoke all on public.cases, public.participants, public.case_progress, public.attempts,
  public.events, public.test_answers, public.stuck_reports from anon, authenticated;

grant select on public.cases to authenticated;
grant select, insert, update on public.participants, public.case_progress to authenticated;
grant select, insert on public.attempts, public.events to authenticated;
grant select on public.test_answers to authenticated;
grant insert (case_id, phase, question_no, answer) on public.test_answers to authenticated;
grant select, insert, delete on public.stuck_reports to authenticated;

create policy read_cases on public.cases for select to authenticated using (true);
create policy own_participant on public.participants for all to authenticated
  using (id = (select auth.uid())) with check (id = (select auth.uid()));
create policy own_progress on public.case_progress for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy own_attempts on public.attempts for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy own_events on public.events for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy own_tests on public.test_answers for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy own_stuck on public.stuck_reports for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

-- Class stuck-points: totals only, and only when at least 5 people reported.
create function public.stuck_summary(p_case text)
returns table (topic text, people bigint)
language sql stable security definer set search_path = ''
as $$
  select s.topic, count(*) from public.stuck_reports s
  where s.case_id = p_case
  group by s.topic
  having count(*) >= 5
$$;
revoke all on function public.stuck_summary(text) from public, anon;
grant execute on function public.stuck_summary(text) to authenticated;
