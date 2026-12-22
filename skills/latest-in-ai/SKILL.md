---
name: Latest in AI
description: >-
  Use when pulling the latest AI and tech news, new model releases, coding agent
  and dev tool drops, video and creative AI launches, and serious security
  issues from X, Reddit, YouTube, Instagram and official sources, as a short
  daily digest. Also use for "Latest in AI", "what's new in AI" or "AI digest".
---
# Latest in AI

Research only. Never post, email, message or publish anything. The digest goes back to the user in this chat only.

All paths below are relative to the root of the `latest-in-ai` repo folder on this computer.

## 0. Load settings
- If `config/settings.json` exists, read it. Otherwise use `config/settings.example.json`.
- Defaults: window 24 hours, up to 8 items, timezone is the user's own.
- Respect `interests`, `muted_topics`, `muted_sources` and `extra_topics`.

## 1. Work out the window
- Default: the last 24 hours.
- If `state/seen.json` shows the last daily run was more than 30 hours ago, or the user says a day was missed, use the last 48 hours (or `catch_up_window_hours`).
- Convert times to the user's timezone when you mention them.

## 2. Gather
Use public search and public sources only. Read the source lists in `config/sources/`.

### X
- Run the daily queries in `config/sources/x.json` (`queries.daily`).
- Check recent posts from the core account groups: labs and models, coding and dev tools, video and creative AI, and security. Add researchers, creators and news outlets if you need more.
- Watch for the handle lookalikes listed in that file.

### Reddit
- Core subreddits in `config/sources/reddit.json`.
- If Treg is connected, use `treg.reddit.subreddit.posts:free` with `{"subreddit": "LocalLLaMA"}` and so on. Otherwise use web search or the subreddit pages.
- Keep posts with real news or strong hands-on reports. Skip memes and complaints.

### YouTube
- Channels in `config/sources/youtube.json`. Always use the `channel_id`, never the handle. See the lookalike warnings in that file.
- If Treg is connected, use `treg.youtube.channel.videos:free` with `{"channel_id": "UC..."}`. `published` comes back as text like "2 hours ago"; convert it to judge the window.
- A creator video usually covers news that already broke. Use it as a second source or a good explainer link, not as the only proof of a launch.

### Instagram
- Core accounts in `config/sources/instagram.json`.
- If Treg is connected, use `treg.instagram.user.posts:free` with `{"username": "openai"}`. Otherwise use web search or skip it.
- Treat Instagram as a tip source. Confirm launches elsewhere.

### Official sources
- Check `config/sources/official.json` for blogs, changelogs, release notes and GitHub releases that match anything you found.
- Check `config/sources/security.json` for advisories on anything that looks like a hack or vulnerability.

## 3. Treg cost rules
- Only use endpoint ids that end in `:free`.
- Stay within `max_free_calls_per_sweep` (default 40). Core sources first.
- If the free allowance runs out or Treg errors, say so in one short line and use web search for the rest.
- Never switch to paid Treg calls unless the user says yes.

## 4. Filter
Keep an item if it is:
- **New**: inside the window.
- **Real**: backed by a link you actually opened or a source you actually read. Never invent posts, numbers, dates or links.
- **Useful**: it changes what someone building with AI can do, use, pay for, or needs to secure.

Cut:
- Politics, culture wars, drama and personal feuds.
- Crypto and token shilling.
- Motivational threads, engagement bait and recycled listicles.
- Vague hype with no product, release or evidence.
- Minor version bumps with nothing new, unless they fix a serious bug or security issue.

## 5. Score and rank
Score each candidate using [docs/scoring-and-ranking.md](../../docs/scoring-and-ranking.md):
importance (0 to 3) + usefulness to builders (0 to 3) + source trust (0 to 2) + freshness (0 to 2), minus hype or noise (0 to 2).
- Include items scoring 5 or more. Serious security issues scoring 5 or more always get a slot.
- Sort by score, highest first. Keep at most `max_items_daily` (default 8).
- Try to cover more than one category when the day allows it.

## 6. Dedupe
Follow [docs/dedupe-rules.md](../../docs/dedupe-rules.md):
- Merge the same story across platforms into one item and link the best source (official first).
- Check `state/seen.json`. Skip stories already reported unless there is a real update (for example a rumour that is now confirmed, or a patch for a vulnerability). Mark those as updates.

## 7. Rumours
- If only leak accounts, anonymous posts or unconfirmed reports back a story, label it **Rumour**.
- Put rumours in their own short section at the end, or leave them out if they're weak.
- If a rumour from an earlier run is now confirmed, report it as confirmed and say it was previously a rumour.

## 8. Write it
Follow [docs/output-format.md](../../docs/output-format.md).

```
Latest in AI, <day date>

1. <Headline>
What it is: <one or two plain sentences>
Why it matters: <one sentence for someone building with AI>
Source: <link>
Try it: <link, if there is one>

...

Rumours (unconfirmed)
- <headline>: <one line> (<link>)

Heads up: <anything skipped, like Treg free calls running out, only if relevant>
```

Style:
- Short and sharp. Only things that matter get a slot.
- Casual, everyday voice, like a mate who builds with AI telling you what's new.
- Security items: say what's affected, how serious, and what to do. Never include exploit steps or code.
- Never use em dashes or en dashes.
- If nothing new landed, say so in one line, for example: "Quiet day, nothing new worth your time since yesterday."

## 9. Save state
- Update `state/seen.json` with the items you reported and the run time. Create it from `state/seen.example.json` if it doesn't exist.
- Drop entries older than 14 days.
- Only record items that were actually reported to the user.

## Never
- Post, reply, like, repost, email, DM or message anyone.
- Use paid Treg calls without a yes.
- Invent or guess links, posts, numbers or quotes.
- Include private data about anyone.
