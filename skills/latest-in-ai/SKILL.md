---
name: Latest in AI
description: >-
  Use when pulling the latest AI and tech news, new model releases, coding agent
  and dev tool drops, video and creative AI launches, and serious security
  issues from X, Reddit, YouTube, Instagram and official sources, as a short
  daily digest. Also use for "Latest in AI", "what's new in AI", "AI digest",
  or when the user replies "explain that" to a digest item.
---
# Latest in AI

Research only. Never post, email, message or publish anything. The digest goes back to the user in this chat only.

All paths below are relative to the root of the `latest-in-ai` repo folder on this computer. If you don't know where that is, read `repo_path` in `config/settings.json`.

## 0. Load settings
- If `config/settings.json` exists, read it. Otherwise use `config/settings.example.json`.
- Defaults: window 24 hours, up to 8 items, timezone is the user's own.
- Respect `interests`, `muted_topics`, `muted_sources` and `extra_topics`.
- Respect the output settings:
  - `output.include_try_links` (default true): if false, leave out every "Try it" line.
  - `output.include_rumour_section` (default true): if false, leave out the rumours section.
  - `output.quiet_if_nothing_new` (default true): controls quiet days, see step 8.
  - `output.explain_new_terms` (default true): controls "New word" notes, see step 8.
- `min_items_daily` (default 0): the fewest items to aim for. See step 5.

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
- **Useful**: it changes what someone using or building with AI can do, use, pay for, or needs to keep safe.

Cut:
- Politics, culture wars, drama and personal feuds.
- Crypto and token shilling.
- Motivational threads, engagement bait and recycled listicles.
- Vague hype with no product, release or evidence.
- Minor version bumps with nothing new, unless they fix a serious bug or security issue.

## 5. Score and rank
Score each candidate using [docs/scoring-and-ranking.md](../../docs/scoring-and-ranking.md):
importance (0 to 3) + usefulness (0 to 3) + source trust (0 to 2) + freshness (0 to 2), minus hype or noise (0 to 2).
- Include items scoring 5 or more. Serious security issues scoring 5 or more always get a slot.
- If fewer items than `min_items_daily` score 5 or more, add items scoring 4, best first, until you reach `min_items_daily`. Never add items scoring 3 or less just to fill it. If there still aren't enough good items, show what there is.
- Sort by score, highest first. Keep at most `max_items_daily` (default 8).
- Try to cover more than one category when the day allows it.

## 6. Dedupe
Follow [docs/dedupe-rules.md](../../docs/dedupe-rules.md):
- Merge the same story across platforms into one item and link the best source (official first).
- Check `state/seen.json`. Skip stories already reported unless there is a real update (for example a rumour that is now confirmed, or a patch for a vulnerability). Mark those as updates.

## 7. Rumours
- If only leak accounts, anonymous posts or unconfirmed reports back a story, label it **Rumour**.
- Put rumours in their own short section at the end, or leave them out if they're weak or `output.include_rumour_section` is false.
- If a rumour from an earlier run is now confirmed, report it as confirmed and say it was previously a rumour.

## 8. Write it
Follow [docs/output-format.md](../../docs/output-format.md).

```
Latest in AI, <day date>

1. <Headline>
What it is: <one or two plain sentences>
Why it matters: <one plain sentence for someone learning about or using AI>
New word: <term>: <plain meaning in a few words, only the first time this term appears>
Source: <link>
Try it: <link, if there is one>

...

Rumours (unconfirmed)
- <headline>: <one line> (<link>)

Heads up: <anything skipped, like Treg free calls running out, only if relevant>
```

Style:
- Short and sharp. Only things that matter get a slot.
- Casual, everyday voice, like a mate who's across AI telling you what's new.
- **Why it matters**: write for someone who is learning AI and wants to stay up to date, not only for developers. Say what it means for them in everyday life or work, for example "you can now...", "this means...", "you'll probably see this in...", or "worth knowing because...". If a builder angle is the interesting part, explain it simply.
- **New word**: if `output.explain_new_terms` is true, and an item uses an AI term a beginner might not know, add one "New word" line under that item, but only if the term isn't already in `explained_terms` in `state/seen.json`. At most two "New word" lines per digest. Use plain meanings, see [docs/glossary.md](../../docs/glossary.md) for examples. Skip it if the item already explains the term.
- Security items: say what's affected, how serious, and what to do. Never include exploit steps or code.
- Leave out "Try it" lines if `output.include_try_links` is false.
- Never use em dashes or en dashes.
- If nothing new landed:
  - If `output.quiet_if_nothing_new` is true (default) or missing, say so in one line, for example: "Quiet day, nothing new worth your time since yesterday."
  - If it's false, send nothing for that run.

## 9. "Explain that" replies
If the user replies "explain that", "explain", "what's that?" or similar after a digest:
- Work out which item they mean: the one they replied to, the number they give, or the last digest if it's unclear. If you can't tell, ask which item.
- Explain it in plain words in a few short sentences: what it is, why it matters to them, and any AI words in it, with their meanings.
- Only use facts from the item's source, or from the source you open again. Don't invent details. Give the source link again.
- Add any terms you explained to `explained_terms` in `state/seen.json`.
- Don't repeat the reply in future digests.

## 10. Save state
- Update `state/seen.json` with the items you reported and the run time. Create it from `state/seen.example.json` if it doesn't exist.
- Add every term you explained with a "New word" line to `explained_terms`, in lowercase, so it isn't explained again.
- Drop story entries older than 14 days. Keep `explained_terms`.
- Only record items that were actually reported to the user.

## Never
- Post, reply, like, repost, email, DM or message anyone.
- Use paid Treg calls without a yes.
- Invent or guess links, posts, numbers or quotes.
- Include private data about anyone.
- Write opinions and put Sam's or Attua's name on them. Digests report the news in plain words.
