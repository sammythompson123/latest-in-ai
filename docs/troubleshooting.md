# Troubleshooting

| Problem | What to try |
| --- | --- |
| The bot says it can't find the skill | Ask: "List your saved skills." If Latest in AI isn't there, send it `skills/latest-in-ai/SKILL.md` again and say "Save this as a skill called Latest in AI." |
| The bot can't find the repo files | Ask it where it saved the repo, then tell it the full path. Paths in the skills are relative to the repo root. |
| X search returns nothing | X search can be patchy. Ask the bot to check the official lab accounts directly and use web search for launches. |
| Treg isn't connected | That's fine. The bot falls back to web search for Reddit, YouTube and Instagram. |
| Treg says the free allowance is used up | Wait for the free pool to reset, or let the bot use web search. Don't approve paid calls unless you want to. |
| YouTube results are from the wrong creator | Make sure the bot uses the `channel_id` from `config/sources/youtube.json`, not the handle. Check the lookalike warnings in that file. |
| A source link is broken or 404s | Sites move pages. Ask the bot to find the official page by searching the product name plus "changelog" or "news". |
| Too much noise in the digest | Lower `max_items_daily`, mute topics in `config/settings.json`, or tell the bot to only include items scoring 6 or more. |
| Too few items | Set `use_optional_sources` to true, or ask for a 48 hour window. |
| Stories repeat day to day | Ask the bot to check `state/seen.json` exists and is being updated. See [dedupe-rules.md](dedupe-rules.md). |
| The routine runs at the wrong time | Check `timezone` in `config/settings.json` and tell the bot your timezone. |
| Em dashes show up | Remind the bot: "No em dashes or en dashes, please." The skills and prompts all say this. |
| Config errors | Run `python3 scripts/validate_config.py` to see which file and field is wrong. |
