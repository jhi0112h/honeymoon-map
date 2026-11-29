-- 예약 체크(res:...)도 공유. 예약 키에는 한글·공백이 들어가므로 키 검사를 넓힘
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
  if p_key !~ '^(planEdit|memo|res):' or length(p_key) > 300 or p_key ~ '[[:cntrl:]]' then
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

revoke all on function public.put_state(text, text, text) from public;
grant execute on function public.put_state(text, text, text) to anon, authenticated;
