---
name: Latest in AI breaking
description: >-
  Use for a quick breaking-news check on big AI launches, major lab
  announcements and serious security issues, which only reports back when
  something big actually happened and stays quiet otherwise. Also use when the
  user replies "explain that" to a breaking alert.
---
# Latest in AI breaking

A fast, cheap check between daily digests. Research only. Never post, email, message or publish anything.

Paths are relative to the root of the `latest-in-ai` repo folder. If you don't know where that is, read `repo_path` in `config/settings.json`.

## 0. Settings
- Read `config/settings.json` if it exists, otherwise `config/settings.example.json`.
- If `output.include_try_links` is false, leave out the "Try it" line.

## 1. Window
- Since `last_breaking_check` in `state/seen.json`, or the last 3 hours if there isn't one.
- Never look back more than 12 hours.

## 2. Quick gather
Keep it light. This runs often, so don't do a full sweep.
- X: run `queries.breaking` from `config/sources/x.json` (the core accounts query and the urgent security query).
- Official: glance at the lab news pages in `config/sources/official.json` if X hints at a launch.
- Security: check CISA KEV and the security news sites in `config/sources/security.json` only if something looks serious.
- Reddit, YouTube and Instagram are optional here. If you use Treg, core subreddits only, `:free` endpoints only.

## 3. Is it breaking?
Only alert if at least one of these is true:
- A major lab or product ships a new flagship model or a big new capability (for example a new GPT, Claude, Gemini, Grok, DeepSeek or Qwen generation, or a major new video model).
- A serious security issue: actively exploited vulnerability, supply chain attack on a popular package or extension, or a major breach at an AI or tech company.
- A major outage, shutdown or pricing change that affects people using or building with AI right now.

Not breaking: minor updates, feature rollouts to some users, leaks and rumours, opinion pieces, funding news, drama.

If the story is already in `state/seen.json` and nothing changed, don't alert again.

## 4. Quiet hours
If `breaking_quiet_hours` is set and it's inside that window, don't alert. Hold the item and let the next daily digest include it.

## 5. Output
If something is breaking, send one short alert:

```
Breaking in AI
<Headline>
What happened: <one or two plain sentences>
Why it matters: <one plain sentence for someone learning about or using AI>
New word: <term>: <plain meaning, only the first time this term appears>
Source: <link>
Try it: <link, if there is one>
```

If nothing is breaking, send nothing at all. No "nothing new" message. Just update `last_breaking_check`.

"Why it matters" is in plain words for someone learning AI, not only developers. Add a "New word" line only if `output.explain_new_terms` isn't false and the term isn't already in `explained_terms` in `state/seen.json`. Then add it to `explained_terms`.

If the user replies "explain that" to an alert, explain it in a few plain sentences using only facts from the source, and give the link again.

Security alerts say what's affected and what to do. Never include exploit steps.

Casual voice. Never use em dashes or en dashes. Don't attribute opinions to Sam or Attua.

## 6. Save state
- Update `last_breaking_check`.
- If you alerted, add the item to `state/seen.json` with `"reported_in": ["breaking"]` so the daily digest can mention it as "already flagged" instead of repeating it in full.
