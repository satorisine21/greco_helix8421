-- 02_leaderboard_view.sql
-- View matches app query: id,name,avg_score,distance_to_satoshi

create or replace view public.leaderboard as
select
  s.id,
  s.name,
  ((s.cryptography + s.coding + s.vision + s.impact + s.credibility) / 5.0) as avg_score,
  sqrt(
    power(10 - s.cryptography, 2) +
    power(10 - s.coding, 2) +
    power(10 - s.vision, 2) +
    power(10 - s.impact, 2) +
    power(10 - s.credibility, 2)
  ) as distance_to_satoshi
from public.submissions s
order by distance_to_satoshi asc;
