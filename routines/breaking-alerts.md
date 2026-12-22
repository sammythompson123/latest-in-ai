# Breaking alert routine (optional)

This is optional. It checks every few hours for big AI news and only messages you when something big happens.

## Ask your bot

```
Set up a routine called "Latest in AI breaking".
Every 3 hours between 7am and 10pm my time, run the Latest in AI breaking skill.
Only message me here if something big actually happened, like a major model launch or a serious security issue.
If nothing big happened, stay completely quiet.
Research only: never post, email or message anyone else.
```

## What the routine should do

- **When**: every few hours (`breaking_check_every_hours`, default 3), outside your quiet hours (`breaking_quiet_hours`, default 10pm to 7am).
- **What**: a light check of core official accounts, lab news pages and security sources. Not a full sweep.
- **Alert only when**: a major new model or capability ships, a serious security issue or hack lands, or there's a major outage or pricing change that affects builders.
- **Otherwise**: send nothing. Update `last_breaking_check` in `state/seen.json`.
- **No repeats**: if the daily digest or an earlier alert already covered it, don't alert again.

## Tips

- If you get too many alerts, ask the bot to only alert on flagship model launches and critical security issues.
- If you'd rather not get alerts at all, just don't set this routine up. The daily digest still catches everything.
