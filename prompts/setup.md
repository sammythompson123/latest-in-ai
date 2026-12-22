# Setup prompt

Paste this into your Grok Bot after you've given it this repo (see [INSTALL.md](../INSTALL.md)).

```
Please set up Latest in AI from the latest-in-ai repo I've given you.

1. Find the repo folder on your computer. If I uploaded a zip, unzip it first.
2. Save skills/latest-in-ai/SKILL.md as a skill called "Latest in AI".
3. Save skills/latest-in-ai-breaking/SKILL.md as a skill called "Latest in AI breaking".
4. Save skills/latest-in-ai-weekly/SKILL.md as a skill called "Latest in AI weekly".
5. Copy config/settings.example.json to config/settings.json and set the timezone to mine. Ask me if you're not sure which timezone I'm in.
6. Copy state/seen.example.json to state/seen.json.
7. Run python3 scripts/validate_config.py and tell me if anything fails.
8. Check which sources you can reach: X public search, web search, and whether Treg is connected. Only use free Treg endpoints.
9. Do one test run of Latest in AI and show me the result.

Rules: research only. Never post, email or message anyone. Never use paid Treg calls unless I say yes. Never use em dashes.
```
