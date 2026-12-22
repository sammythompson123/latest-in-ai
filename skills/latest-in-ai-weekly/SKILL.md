---
name: Latest in AI weekly
description: >-
  Use for a weekly roundup of the biggest AI and tech news from the last 7
  days: the launches that mattered, what changed for builders, and what to
  try next week.
---
# Latest in AI weekly

Research only. Never post, email, message or publish anything.

Paths are relative to the root of the `latest-in-ai` repo folder.

## 1. Window
The last 7 days.

## 2. Gather
- Start from `state/seen.json`: everything reported in daily digests and breaking alerts this week.
- Then do a lighter sweep for anything the daily runs missed, using the main Latest in AI skill's gather steps (X, Reddit, YouTube, Instagram, official sources, security). Same Treg rules: `:free` endpoints only, no paid calls unless the user says yes.
- Check whether rumours from earlier in the week were confirmed, denied or went quiet.

## 3. Pick
- Up to `max_items_weekly` (default 12) items, grouped by theme: models and labs, coding and dev tools, video and creative AI, security.
- Rank with [docs/scoring-and-ranking.md](../../docs/scoring-and-ranking.md), but favour lasting impact over freshness. A launch that changes how people build beats a flashy demo.
- Merge duplicates across the week.

## 4. Output
```
Latest in AI, week of <start date> to <end date>

The big ones
1. <Headline>: <what it is and why it mattered> (<source link>)
2. ...

Models and labs
- <item> (<link>)

Coding and dev tools
- <item> (<link>)

Video and creative AI
- <item> (<link>)

Security
- <item>: <what to do> (<link>)

Rumours that are still unconfirmed
- <item> (<link>)

Worth trying this week
- <tool or feature>: <one line on why> (<try link>)
```

Skip any section with nothing in it. Casual voice, short and sharp. Never use em dashes or en dashes. If it was a quiet week, say so in a line or two and list the few things that did matter.

## 5. Save state
Update `last_weekly_run` in `state/seen.json`.
