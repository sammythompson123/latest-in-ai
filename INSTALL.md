# Install Latest in AI on your Grok Bot

**Built by Sam Thompson from Attua (https://attua.ai)**

**If you are the personal agent doing the setup, follow [AGENTS.md](AGENTS.md) instead.** It has the full steps, including the routines.

## For whoever received this

Send this link to your Grok Bot and say: **set this up for me**.

```
https://github.com/sammythompson123/latest-in-ai
```

That's it. Your bot does the rest and tells you what it set up. The steps below are here if you want to see what happens, or do part of it yourself.

About 5 minutes. No keys or passwords needed.

## Before you start

You need:

- Your own Grok Bot.
- This repo, either as the GitHub link, the zip file or a folder.
- Optional: Treg connected to your bot, for easier Reddit, YouTube and Instagram reading. Free endpoints only.

## Step 1. Get the repo to your bot

Pick one:

- **GitHub link**: send your bot https://github.com/sammythompson123/latest-in-ai and say "Clone this into a folder called latest-in-ai." If it can't clone, it downloads https://github.com/sammythompson123/latest-in-ai/archive/refs/heads/main.zip instead.
- **Zip file**: send the zip to your bot in chat and say "Unzip this and keep it as the latest-in-ai folder."
- **Files**: send the files in chat if that's easier.

## Step 2. Run the setup

Say "Set this up for me", or paste the setup prompt from [prompts/setup.md](prompts/setup.md). Your bot will:

1. Find the repo folder and save its full path in `config/settings.json`.
2. Save the three skills: Latest in AI, Latest in AI breaking and Latest in AI weekly. If it can't save skills, it reads them straight from the repo folder.
3. Create your settings file and set your timezone.
4. Create the seen log so it doesn't repeat stories, unless one already exists.
5. Check the config files, if Python is available.
6. Check which sources it can reach.
7. Do one test run and show you the result.
8. Set up the daily morning digest, then ask you once about breaking alerts and the weekly roundup.

### Manual option

If you'd rather do it yourself, send each file and tell your bot what to do:

1. Send `skills/latest-in-ai/SKILL.md` and say: "Save this as a skill called Latest in AI."
2. Send `skills/latest-in-ai-breaking/SKILL.md` and say: "Save this as a skill called Latest in AI breaking."
3. Send `skills/latest-in-ai-weekly/SKILL.md` and say: "Save this as a skill called Latest in AI weekly."
4. Say: "Copy config/settings.example.json to config/settings.json and set my timezone."
5. Say: "Run Latest in AI."

## Step 3. Check the test run

The test digest should look roughly like [examples/example-daily-digest.md](examples/example-daily-digest.md), but with real news and real links.

Check:

- Items are from the last 24 hours.
- Every item has a source link that works.
- "Why it matters" is in plain words.
- No politics, crypto shilling or hype.
- Rumours are labelled.
- No em dashes.

## Step 4. Routines

Your bot sets up the daily morning digest at 8am your time by default. See [routines/daily-morning.md](routines/daily-morning.md).

Then it asks you once whether you also want:

- **Breaking alerts**: checks at 07:00, 10:00, 13:00, 16:00 and 19:00, and only messages you when something big happens. See [routines/breaking-alerts.md](routines/breaking-alerts.md).
- **Weekly roundup**: Sunday afternoon, ending with one thing to learn that week. See [routines/weekly-roundup.md](routines/weekly-roundup.md).

You can say yes to either, both or neither, and change your mind later.

## Step 5. Make it yours

Edit `config/settings.json`, or just tell your bot:

- `timezone`, `daily_time`: when you get it.
- `max_items_daily`: how long the digest is.
- `min_items_daily`: the fewest items to aim for on slow days (default 0, so quiet days can be short).
- `interests`: turn topics up or down.
- `muted_topics`, `muted_sources`: things you never want to see.
- `output.include_try_links`: set to false to hide "Try it" links.
- `output.explain_new_terms`: set to false to turn off "New word" notes.
- `output.quiet_if_nothing_new`: set to false if you'd rather get no message on quiet days.
- `use_optional_sources`: wider coverage.

Edit `config/sources/*.json` to add or remove sources. Then run `python3 scripts/validate_config.py`.

## Updating later

If you get a newer version of the repo, ask your bot to update Latest in AI. It replaces the files, keeps `config/settings.json` and `state/seen.json`, and saves the skills again with the repo folder path written back in.

## Stuck?

See [docs/troubleshooting.md](docs/troubleshooting.md) and [docs/faq.md](docs/faq.md).
