# Setup prompt

Paste this into your Grok Bot after you've given it this repo (see [INSTALL.md](../INSTALL.md)).

```
Please set up Latest in AI from the latest-in-ai repo I've given you. Read AGENTS.md in the repo first and follow it for the full setup, including the routines. The steps below are the short version.

1. Find the repo folder on your computer. If I uploaded a zip, unzip it first.
2. Save skills/latest-in-ai/SKILL.md as a skill called "Latest in AI".
3. Save skills/latest-in-ai-breaking/SKILL.md as a skill called "Latest in AI breaking".
4. Save skills/latest-in-ai-weekly/SKILL.md as a skill called "Latest in AI weekly".
5. Copy config/settings.example.json to config/settings.json and set the timezone to mine. Ask me if you're not sure which timezone I'm in.
6. Copy state/seen.example.json to state/seen.json.
7. Run python3 scripts/validate_config.py and tell me if anything fails.
8. Check which sources you can reach: X public search, web search, and whether Treg is connected. Only use free Treg endpoints.
9. Do one test run of Latest in AI and show me the result.
10. Set up the routines from AGENTS.md: "Latest in AI morning" every day at 8am my time, "Latest in AI breaking" every 3 hours between 7am and 10pm, and "Latest in AI weekly" on Sunday at 5pm. Skip the breaking and weekly ones if I say I only want the daily digest.
11. Tell me what you set up, including the routine times and my timezone.

Rules: research only. Never post, email or message anyone. Never use paid Treg calls unless I say yes. Never use em dashes.
```
