# FAQ

**Do I need Treg?**
No. Treg makes Reddit, YouTube and Instagram easier to read, but the skills fall back to web search without it. X public search and official sites work without Treg.

**Will this cost me money?**
Not through Treg if you stick to the rules. The skills only use Treg endpoints ending in `:free`, and they never switch to paid calls unless you say yes. If the free daily allowance runs out, the bot says so and uses web search.

**Does it post anything for me?**
No. It's research only. It never posts, replies, likes, emails or messages anyone. The digest comes back to you in your chat with your bot.

**Can I change the sources?**
Yes. Edit the files in `config/sources/`. See [config/sources/README.md](../config/sources/README.md). Run `python3 scripts/validate_config.py` afterwards.

**Can I change what it focuses on?**
Yes. Set `interests`, `extra_topics`, `muted_topics` and `muted_sources` in `config/settings.json`. For example, set `video_image_creative_ai` to `high` and `ai_business_and_funding` to `off`.

**Why did I get the same story two days in a row?**
It should only repeat if there's a real update, and then it starts with "Update:". If it repeats without an update, ask your bot to check `state/seen.json` and the dedupe rules.

**Why is the digest empty?**
Either it was a quiet day, or a source failed. Ask: "Which sources did you check for Latest in AI today?" If X search or web search failed, try again later.

**What timezone does it use?**
Yours. Set `timezone` in `config/settings.json`, and tell your bot your timezone when you set up the routine.

**I'm new to AI. Will I understand the digest?**
Yes, that's who it's for. Each item says what it is and why it matters in plain words, and the first time an AI term comes up you get a one-line "New word" note. Reply "explain that" to any item for more, and see [glossary.md](glossary.md) for common AI words.

**Do I get breaking alerts and a weekly roundup?**
Only if you want them. The daily morning digest is the default. During setup your bot asks once whether you also want breaking alerts or the weekly roundup.

**Who built this?**
Latest in AI was built by Sam Thompson from Attua (https://attua.ai).

**How do I stop the daily digest?**
Ask your bot: "Pause the Latest in AI morning routine." Or "Delete it" to remove it.

**Why are some YouTube channels listed with odd handles?**
Some obvious handles belong to unrelated channels. The channel id is the reliable way to find the right one, so the list uses channel ids. See the lookalike warnings in `config/sources/youtube.json`.

**Is anything private in this repo?**
No. It only lists public sources. See [privacy.md](privacy.md).
