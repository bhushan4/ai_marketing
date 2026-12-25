-- PostgreSQL. One row per idea per month, from every channel, next to the margin it earned.

create table ideas (
    idea        text primary key check (idea ~ '^[A-Z]{2}[0-9]{3}$' or idea = 'unknown'),
    name        text not null,
    person      text,
    promise     text,
    status      text not null default 'live' check (status in ('live', 'changed', 'stopped')),
    started_on  date
);
insert into ideas (idea, name) values ('unknown', 'No idea ID found');

create table spend (
    day      date not null,
    channel  text not null,
    item     text not null,                                   -- ad name, sponsorship, tool
    idea     text not null default 'unknown' references ideas,
    amount   numeric(12, 2) not null check (amount >= 0),
    primary key (day, channel, item)
);

create table customers (
    customer_id  text primary key,
    first_idea   text not null default 'unknown' references ideas,  -- set once, at first touch
    joined_on    date not null,
    margin_60d   numeric(12, 2) not null default 0             -- margin in the first 60 days, so far
);

create view ideas_by_month as
with s as (
    select date_trunc('month', day)::date as month, idea, sum(amount) as spend
    from spend
    group by 1, 2
), c as (
    select date_trunc('month', joined_on)::date as month,
           first_idea as idea,
           count(*) as customers,
           count(*) filter (where joined_on > current_date - 60) as immature,
           sum(margin_60d) as margin_60d
    from customers
    group by 1, 2
)
select month,
       idea,
       coalesce(s.spend, 0)      as spend,
       coalesce(c.customers, 0)  as customers,
       coalesce(c.immature, 0)   as immature,
       coalesce(c.margin_60d, 0) as margin_60d
from s
full outer join c using (month, idea);

-- Payback per idea for one month. Null payback means nothing was spent.
select idea,
       spend,
       customers,
       immature,
       margin_60d,
       round(margin_60d / nullif(spend, 0), 2) as payback
from ideas_by_month
where month = date '2026-10-01'
order by payback desc nulls last;
