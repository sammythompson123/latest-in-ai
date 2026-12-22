# Daily morning routine (default)

This is the default routine, and setup creates it for you. It sends you the Latest in AI digest every morning.

If you ever need to set it up again yourself, ask your bot:

```
Set up a daily routine called "Latest in AI morning".
Every day at 8am my time, run the Latest in AI skill and send me the digest here in this chat.
If a day was missed, cover the last 48 hours.
If nothing new landed, send one short line saying it was a quiet day.
Research only: never post, email or message anyone else.
```

Change "8am" to whatever time suits you. If you set `daily_time` in `config/settings.json`, mention that time so they match.

## What the routine should do

Written as intent, so it works whatever scheduling tools your bot has:

- **When**: once a day, at your chosen morning time, in your timezone.
- **What**: run the Latest in AI skill end to end, including loading settings, working out the window, gathering, filtering, scoring, deduping and writing. If the skill isn't saved, read `skills/latest-in-ai/SKILL.md` from the repo folder (`repo_path` in `config/settings.json`).
- **Where**: reply in your chat with the bot only.
- **Memory**: update `state/seen.json` so tomorrow's digest doesn't repeat today, and so "New word" notes don't repeat.
- **Quiet days**: one line is fine. If `output.quiet_if_nothing_new` is false, no message on quiet days.
- **Problems**: if a source fails (X search down, Treg free allowance used up), still send the digest from what worked, and add one line saying what was skipped.

## Check it's working

After the first scheduled run, ask: "Show me the Latest in AI routine and when it last ran." If it didn't run, check the time and timezone.
