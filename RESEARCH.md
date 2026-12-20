# Research & learning loop

## Every day (free) — before picking the topic
1. Read `learnings.md` (rules, **production lessons**, running experiment) and the last 7 rows of `videos.csv`.
2. Pick the topic: first unchecked backlog item in `topics.md` that fits the rules, unless a web search shows a timely angle
   (season, news, a viral science fact this week) for another backlog item or a new one. Fact-check with web search.
3. Apply the running experiment (e.g. today's hook style) and record it in the new `videos.csv` row (`experiment` column).
4. Grow the backlog: add 2 new topic ideas per run you researched (with a draft twist-hook line each) to `topics.md`.
   Avoid repeating a topic or a hook already in `videos.csv`.

## Mondays only, in the 12:00-slot run only (vidIQ, ≤ 20 credits; check `vidiq_balance` first and skip paid steps below 40 credits)
1. `vidiq_user_videos` (5) for `UCg96_yp-0gSZ6wPL_urRg_w`: fill `views_d2` / `views_d7` / `views_d28` for rows whose
   age (days since `date`) matches ±1 day, else leave empty; update `likes_d7`.
2. `vidiq_channel_analytics` (5), report `top_videos`, metrics views, engagedViews, averageViewPercentage, averageViewDuration,
   last 28 days: fill `avg_view_pct`.
3. `vidiq_outliers` (5) contentType `short`, keyword from the best category this month (e.g. "how ancient people made"):
   note 3 breakout titles/hooks (outlier score ≥ 3) in `topics.md` as new backlog ideas adapted to our format. Never copy.
4. Optional (5): `vidiq_channel_analytics` report `audience_retention` for last week's best video → where viewers drop;
   write the lesson (e.g. "drop at 8 s when the home example runs long") into `learnings.md`.
5. **Stayed-to-watch %** is only in YouTube Studio (not in vidIQ or the API). In the Monday run's final message, ask the owner for a
   screenshot of Analytics → "What viewers did" (28 days). When one is shared in a session, fill `stayed_pct` in `videos.csv` for each listed video
   and compare openings: what did the ≥ 70 % videos show on frame 1? Write it into rule 6 of `learnings.md`.
6. Update `learnings.md`: compare the experiment arms by median views_d7, promote/demote rules (cite numbers), log the change.
   Re-rank `topics.md` backlog by the rules. Commit "Weekly learnings <date>".
6. Include a 3-line summary (best video, what changed in the playbook, next experiment) in the day's notification to the owner.

## End of every run (free)
Append 1–3 lines to **Production lessons** in `learnings.md`: what went wrong and the fix (voice pace, a storyboard problem,
a render failure), or a trick that worked. Say which episode. Don't repeat a lesson that's already listed; merge it instead.
On Mondays, also check the lessons against results: if videos following a lesson did better, move it into **Rules**.
