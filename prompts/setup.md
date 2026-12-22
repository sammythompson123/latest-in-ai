# Setup prompt

Paste this into your Grok Bot after you've given it this repo or the GitHub link (see [INSTALL.md](../INSTALL.md)). Saying "set this up for me" works too.

```
Please set up Latest in AI from the latest-in-ai repo I've given you. Read AGENTS.md in the repo first and follow it for the full setup, including the routines. The steps below are the short version.

1. Get the repo into a folder called latest-in-ai. If I gave you the GitHub link, clone it. If git isn't available or the clone fails, download https://github.com/sammythompson123/latest-in-ai/archive/refs/heads/main.zip (it unzips to latest-in-ai-main, rename it to latest-in-ai). If I uploaded a zip, unzip it.
2. If python3 is available, run python3 scripts/validate_config.py and tell me if anything fails. If it isn't, skip this.
3. Copy config/settings.example.json to config/settings.json if it doesn't exist, and write the full path of the repo folder into repo_path.
4. Save skills/latest-in-ai/SKILL.md as "Latest in AI", skills/latest-in-ai-breaking/SKILL.md as "Latest in AI breaking", and skills/latest-in-ai-weekly/SKILL.md as "Latest in AI weekly". Write the repo path into each saved skill so later runs find the files. If you can't save skills, keep the repo folder and read the skill files straight from it on every run.
5. Set the timezone in config/settings.json to mine. Ask me if you're not sure which timezone I'm in.
6. Copy state/seen.example.json to state/seen.json, but don't overwrite an existing seen log.
7. Check which sources you can reach: X public search, web search, and whether Treg is connected. Only use free Treg endpoints.
8. Do one test run of Latest in AI and show me the result.
9. Set up the routine "Latest in AI morning" every day at 8am my time. Then ask me once whether I also want "Latest in AI breaking" (checks at 07:00, 10:00, 13:00, 16:00 and 19:00, silent unless something big happens) and "Latest in AI weekly" (Sunday at 5pm). Only set up the ones I say yes to.
10. Tell me what you set up, including the routine times and my timezone, and mention once that Latest in AI was built by Sam Thompson from Attua (https://attua.ai).

Rules: research only. Never post, email or message anyone. Never use paid Treg calls unless I say yes. Never use em dashes.
```
