-- 糖葫蘆九九乘法：全班練習紀錄（可以重複執行，不會刪除已有的紀錄）
-- 用法：Supabase 專案 → SQL Editor → 清空舊內容 → 貼上全部 → Run
-- 公開網頁只能「新增」紀錄，不能讀、改、刪。老師在 Supabase 後台看成績。

create table if not exists public.tanghulu_practice (
  id         uuid primary key,
  no         smallint    not null check (no between 1 and 99),
  mode       text        not null check (mode in ('make', 'pay', 'fast')),
  score      smallint    not null check (score between 0 and 200),
  miss       text[]      not null default '{}'
             check (cardinality(miss) <= 6 and length(array_to_string(miss, ',')) <= 120),
  created_at timestamptz not null default now()
);

alter table public.tanghulu_practice enable row level security;

revoke all on public.tanghulu_practice from anon, authenticated;
grant insert (id, no, mode, score, miss) on public.tanghulu_practice to anon;

do $$
begin
  if not exists (select 1 from pg_policies
                 where schemaname = 'public' and tablename = 'tanghulu_practice' and policyname = '網頁可以新增紀錄') then
    create policy "網頁可以新增紀錄" on public.tanghulu_practice for insert to anon with check (true);
  end if;
end $$;

-- 老師看的總表：Table Editor → tanghulu_class_summary
create or replace view public.tanghulu_class_summary with (security_invoker = true) as
select no                                      as "座號",
       count(*)                                as "回合",
       round(avg(score) filter (where mode <> 'fast'), 1) as "10題平均答對",
       max(score) filter (where mode = 'fast') as "60秒最高",
       max(created_at) at time zone 'Asia/Taipei' as "最後練習"
from public.tanghulu_practice
group by no
order by no;

revoke all on public.tanghulu_class_summary from anon, authenticated;

-- 檢查結果：把這一列截圖或貼給 Claude
select
  (select string_agg(column_name || ':' || udt_name, ', ' order by ordinal_position)
     from information_schema.columns where table_schema = 'public' and table_name = 'tanghulu_practice') as "欄位",
  (select relrowsecurity from pg_class where oid = 'public.tanghulu_practice'::regclass)                as "RLS 開啟（要 true）",
  (select string_agg(policyname || '/' || cmd, ', ')
     from pg_policies where schemaname = 'public' and tablename = 'tanghulu_practice')                   as "規則（只能有一條）",
  has_column_privilege('anon', 'public.tanghulu_practice', 'score', 'insert')                            as "網頁可新增（要 true）",
  has_any_column_privilege('anon', 'public.tanghulu_practice', 'select')                                 as "網頁可讀取（要 false）",
  (select count(*) from public.tanghulu_practice)                                              as "目前筆數",
  has_table_privilege('anon', to_regclass('public.practice'), 'select')                       as "原本的 practice 表權限（只檢查，沒有更動）";
