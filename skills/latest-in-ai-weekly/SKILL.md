---
name: Latest in AI weekly
description: >-
  Use for a weekly roundup of the biggest AI and tech news from the last 7
  days: the launches that mattered, what changed, what to try next, and one
  thing to learn this week. Also use when the user replies "explain that" to a
  roundup item.
---
# Latest in AI weekly

Research only. Never post, email, message or publish anything.

Paths are relative to the root of the `latest-in-ai` repo folder. If you don't know where that is, read `repo_path` in `config/settings.json`.

## 0. Settings
- Read `config/settings.json` if it exists, otherwise `config/settings.example.json`.
- If `output.include_try_links` is false, leave out "Worth trying this week".

## 1. Window
The last 7 days.

## 2. Gather
- Start from `state/seen.json`: everything reported in daily digests and breaking alerts this week.
- Then do a lighter sweep for anything the daily runs missed, using the gather steps in the main skill file, `skills/latest-in-ai/SKILL.md` (section 2, Gather: X, Reddit, YouTube, Instagram, official sources, security). Same Treg rules: `:free` endpoints only, no paid calls unless the user says yes.
- Check whether rumours from earlier in the week were confirmed, denied or went quiet.

## 3. Pick
- Up to `max_items_weekly` (default 12) items, grouped by theme: models and labs, coding and dev tools, video and creative AI, security.
- Rank with [docs/scoring-and-ranking.md](../../docs/scoring-and-ranking.md), but favour lasting impact over freshness. A launch that changes how people use or build with AI beats a flashy demo.
- Merge duplicates across the week.

## 4. One thing to learn this week
- Pick one AI idea or term that came up this week and is worth understanding, especially one a beginner would find useful.
- Write one or two plain sentences on what it is and why it's worth knowing.
- Add one explainer link you actually opened and checked, for example an official guide, a clear creator explainer or a good article. Never invent a link. If you can't find a good one, leave the link out.
- Prefer a term that fits this week's news. [docs/glossary.md](../../docs/glossary.md) can help with the plain meaning, but the explainer link must be a real page you found.

## 5. Output
```
Latest in AI, week of <start date> to <end date>

The big ones
1. <Headline>: <what it is and why it mattered, in plain words> (<source link>)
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

One thing to learn this week
<Term or idea>: <one or two plain sentences>
Explainer: <link>
```

Skip any section with nothing in it, except "One thing to learn this week", which always goes at the end. Casual voice, short and sharp, plain words for someone learning AI. Never use em dashes or en dashes. If it was a quiet week, say so in a line or two and list the few things that did matter.

If the user replies "explain that" to a roundup item, explain it in a few plain sentences using only facts from the source, and give the link again. Add any terms you explained to `explained_terms` in `state/seen.json`.

Don't attribute opinions to Sam or Attua.

## 6. Save state
Update `last_weekly_run` in `state/seen.json`.
