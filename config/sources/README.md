# Sources

These are the public source lists the Latest in AI skills read. Everything here is public: official lab and product accounts, well-known public AI creators and news outlets, public subreddits, public YouTube channels and public Instagram accounts.

| File | What's in it |
| --- | --- |
| `x.json` | Public X accounts grouped by topic, public search queries for the daily sweep and the breaking check, and X handle lookalikes to avoid. |
| `reddit.json` | Public subreddits, marked core or optional, plus the Treg endpoint to use. |
| `youtube.json` | Public YouTube channels with verified channel ids, plus lookalike handle warnings. |
| `instagram.json` | Public Instagram accounts, marked core or optional. |
| `official.json` | Official blogs, changelogs, release notes and GitHub releases. |
| `security.json` | Security advisories, databases and news sites, plus rules for what counts as serious. |

## How the bot uses them

1. Start with the **core** sources. That's enough for a normal day.
2. Add **optional** sources if the core ones turn up little, or if you want wider coverage.
3. Always confirm a launch on an official source when you can, and use that as the source link.

## Budget tip for Treg

The free Treg allowance is shared across the day. A core sweep is roughly:

- 8 core subreddits
- 16 YouTube channels
- 6 to 9 core Instagram accounts

That's about 30 to 35 free calls. Adding every optional source pushes it higher, so only do that if you need to.

## Customising

- Add a source by copying an existing entry in the right file and filling in the fields.
- Remove a source by deleting its entry, or set `"priority": "optional"` so it's only used when needed.
- For YouTube, always use the channel id (starts with `UC`). Open the channel page and check the id matches before adding it.
- After editing, run `python3 scripts/validate_config.py` to check the files still parse.
