-- 허니문 지도: 일정 편집·장소 메모 공유용 스키마
-- Supabase 대시보드 → SQL Editor에 붙여넣고 실행 (여러 번 실행해도 안전)
--
-- 구조
--   trips       공유 코드 1개 = 여행 1개
--   trip_state  (공유 코드, 키) → 값.  키는 'planEdit:<도시>' 또는 'memo:<도시>:<장소키>'
-- 보안
--   두 테이블 모두 RLS를 켜고 정책을 두지 않아 anon 키로는 직접 읽기·쓰기 불가.
--   아래 RPC 함수(security definer)만 열어 두고, 공유 코드를 아는 경우에만 읽고 쓸 수 있게 함.

create table if not exists public.trips (
  code       text primary key,
  created_at timestamptz not null default now()
);

create table if not exists public.trip_state (
  code       text not null references public.trips(code) on delete cascade,
  key        text not null,
  value      text not null,
  updated_at timestamptz not null default now(),
  primary key (code, key)
);

alter table public.trips      enable row level security;
alter table public.trip_state enable row level security;
revoke all on public.trips, public.trip_state from anon, authenticated;

-- 새 공유 코드 만들기 (20자리 16진수)
create or replace function public.create_trip()
returns text
language plpgsql
security definer
set search_path = public
as $$
declare c text;
begin
  -- 남용 방지: 1시간에 새 코드 20개까지
  if (select count(*) from trips where created_at > now() - interval '1 hour') >= 20 then
    raise exception 'too many trips created recently';
  end if;
  c := substr(replace(gen_random_uuid()::text, '-', ''), 1, 20);
  insert into trips(code) values (c);
  return c;
end $$;

-- 공유된 값 전부 읽기
create or replace function public.get_state(p_code text)
returns table(key text, value text, updated_at timestamptz)
language plpgsql
security definer
set search_path = public
as $$
begin
  if not exists (select 1 from trips t where t.code = p_code) then
    raise exception 'unknown share code';
  end if;
  return query select s.key, s.value, s.updated_at from trip_state s where s.code = p_code;
end $$;

-- 값 저장 (p_value가 null이면 삭제)
create or replace function public.put_state(p_code text, p_key text, p_value text)
returns void
language plpgsql
security definer
set search_path = public
as $$
begin
  if not exists (select 1 from trips t where t.code = p_code) then
    raise exception 'unknown share code';
  end if;
  if p_key !~ '^(planEdit|memo):[A-Za-z0-9:_-]{1,120}$' then
    raise exception 'invalid key';
  end if;
  if p_value is null then
    delete from trip_state where code = p_code and key = p_key;
    return;
  end if;
  if length(p_value) > 200000 then
    raise exception 'value too large';
  end if;
  if (select count(*) from trip_state where code = p_code) >= 2000
     and not exists (select 1 from trip_state where code = p_code and key = p_key) then
    raise exception 'too many keys';
  end if;
  insert into trip_state(code, key, value, updated_at) values (p_code, p_key, p_value, now())
  on conflict (code, key) do update set value = excluded.value, updated_at = now();
end $$;

revoke all on function public.create_trip()                  from public;
revoke all on function public.get_state(text)                from public;
revoke all on function public.put_state(text, text, text)    from public;
grant execute on function public.create_trip()               to anon, authenticated;
grant execute on function public.get_state(text)             to anon, authenticated;
grant execute on function public.put_state(text, text, text) to anon, authenticated;
