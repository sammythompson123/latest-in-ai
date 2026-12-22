# Weekly roundup routine (optional, off by default)

This is off unless you say yes when your bot asks during setup. It sends a roundup of the week, ending with one thing to learn that week.

If you want it later, ask your bot:

```
Set up a weekly routine called "Latest in AI weekly".
Every Sunday at 5pm my time, run the Latest in AI weekly skill and send me the roundup here in this chat.
Research only: never post, email or message anyone else.
```

## What the routine should do

- **When**: once a week, on the day and time in `config/settings.json` (`weekly_day`, `weekly_time`), default Sunday 5pm.
- **What**: look back over the last 7 days, start from `state/seen.json`, fill gaps with a lighter sweep, and group by theme. Finish with "One thing to learn this week" and one explainer link. If the skill isn't saved, read `skills/latest-in-ai-weekly/SKILL.md` from `repo_path`.
- **Where**: reply in your chat with the bot only.
- **Memory**: update `last_weekly_run`.
