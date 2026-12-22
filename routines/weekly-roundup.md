# Weekly roundup routine (optional)

## Ask your bot

```
Set up a weekly routine called "Latest in AI weekly".
Every Sunday at 5pm my time, run the Latest in AI weekly skill and send me the roundup here in this chat.
Research only: never post, email or message anyone else.
```

## What the routine should do

- **When**: once a week, on the day and time in `config/settings.json` (`weekly_day`, `weekly_time`), default Sunday 5pm.
- **What**: look back over the last 7 days, start from `state/seen.json`, fill gaps with a lighter sweep, and group by theme.
- **Where**: reply in your chat with the bot only.
- **Memory**: update `last_weekly_run`.
