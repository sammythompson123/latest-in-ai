# Install Latest in AI on your Grok Bot

**If you are the personal agent doing the setup, follow [AGENTS.md](AGENTS.md) instead.** It has the full steps, including the routines.


About 5 minutes. No keys or passwords needed.

## Before you start

You need:

- Your own Grok Bot.
- This repo, either as the zip file or cloned from GitHub.
- Optional: Treg connected to your bot, for easier Reddit, YouTube and Instagram reading. Free endpoints only.

## Step 1. Get the repo to your bot

Pick one:

- **Zip file**: send the zip to your bot in chat and say "Unzip this and keep it as the latest-in-ai folder."
- **GitHub**: if you have access to the repo, tell your bot "Clone <repo link> into a folder called latest-in-ai." For a private repo your bot needs access to it.
- **Files**: send the files in chat if that's easier.

## Step 2. Run the setup prompt

Paste the setup prompt from [prompts/setup.md](prompts/setup.md) into your bot. It will:

1. Find the repo folder.
2. Save the three skills: Latest in AI, Latest in AI breaking and Latest in AI weekly.
3. Create your settings file and set your timezone.
4. Create the seen log so it doesn't repeat stories.
5. Check the config files.
6. Check which sources it can reach.
7. Do one test run and show you the result.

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
- No politics, crypto shilling or hype.
- Rumours are labelled.
- No em dashes.

## Step 4. Set up the daily routine

Paste the routine request from [routines/daily-morning.md](routines/daily-morning.md). For example: "Run Latest in AI every morning at 8am my time."

## Step 5. Optional extras

- **Breaking alerts**: see [routines/breaking-alerts.md](routines/breaking-alerts.md). Only messages you when something big happens.
- **Weekly roundup**: see [routines/weekly-roundup.md](routines/weekly-roundup.md).

## Step 6. Make it yours

Edit `config/settings.json`:

- `timezone`, `daily_time`: when you get it.
- `max_items_daily`: how long the digest is.
- `interests`: turn topics up or down.
- `muted_topics`, `muted_sources`: things you never want to see.
- `use_optional_sources`: wider coverage.

Edit `config/sources/*.json` to add or remove sources. Then run `python3 scripts/validate_config.py`.

## Updating later

If you get a newer version of the repo, replace the files, then ask your bot to save the updated skills again. Your `config/settings.json` and `state/seen.json` are yours, so keep them.

## Stuck?

See [docs/troubleshooting.md](docs/troubleshooting.md) and [docs/faq.md](docs/faq.md).
