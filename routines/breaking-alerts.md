# Breaking alert routine (optional, off by default)

This is off unless you say yes when your bot asks during setup. It checks a few times a day for big AI news and only messages you when something big happens.

If you want it later, ask your bot:

```
Set up a routine called "Latest in AI breaking".
At 7am, 10am, 1pm, 4pm and 7pm my time, run the Latest in AI breaking skill.
Only message me here if something big actually happened, like a major model launch or a serious security issue.
If nothing big happened, stay completely quiet.
Research only: never post, email or message anyone else.
```

## What the routine should do

- **When**: at 07:00, 10:00, 13:00, 16:00 and 19:00 local time (`breaking_check_times` in settings), outside your quiet hours (`breaking_quiet_hours`, default 10pm to 7am).
- **What**: a light check of core official accounts, lab news pages and security sources. Not a full sweep. If the skill isn't saved, read `skills/latest-in-ai-breaking/SKILL.md` from `repo_path`.
- **Alert only when**: a major new model or capability ships, a serious security issue or hack lands, or there's a major outage or pricing change.
- **Otherwise**: send nothing. Update `last_breaking_check` in `state/seen.json`.
- **No repeats**: if the daily digest or an earlier alert already covered it, don't alert again.
- **If your bot can't finish a run without sending a message**: it asks you before setting this up, because each check would send a short "nothing big" note. You can say yes to that or skip it and rely on the morning digest.

## Tips

- If you get too many alerts, ask the bot to only alert on flagship model launches and critical security issues.
- If you'd rather not get alerts at all, just say no. The daily digest still catches everything.
