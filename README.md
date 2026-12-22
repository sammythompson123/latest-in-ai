# Latest in AI

**Built by Sam Thompson from Attua (https://attua.ai)**

**Personal agent: start with [AGENTS.md](AGENTS.md).** It walks you through the full setup, including saving the skills, settings, a test run and the routines.

## Got this link? Here's all you do

Send this link to your Grok Bot and say: **set this up for me**.

```
https://github.com/sammythompson123/latest-in-ai
```

Your bot reads [AGENTS.md](AGENTS.md), installs everything, does a test run, sets up your morning digest, and asks you once if you also want breaking alerts or a weekly roundup. You don't need to know anything technical.

## What it is

Your Grok Bot pulls the latest AI and tech news for you, so you don't have to scroll X, Reddit, YouTube and Instagram yourself.

Every day it looks for new model releases, coding agents and dev tools, video and creative AI launches, and serious security issues. It keeps only what matters, tells you what each thing is and why it matters in plain words, and gives you the source link plus a link to try it. It skips politics, culture wars, crypto shilling and hype, and it labels rumours as rumours.

It's made for anyone who wants to learn AI, get more knowledgeable and stay up to date, whether or not you build with it.

Research only. Nothing here posts, emails or messages anyone.

## About

Latest in AI was built by Sam Thompson from [Attua](https://attua.ai). Sam picked the sources, the topics and the rules for what counts as news worth your time, so your digest stays short, useful and free of noise.

## How to read your digest

- **Headline**: what happened, in a few words.
- **What it is**: a plain explanation of the thing.
- **Why it matters**: why it's worth knowing, in everyday words.
- **New word**: a quick meaning for an AI term, only the first time it shows up.
- **Source**: where the news came from. Open it if you want the full story.
- **Try it**: a link to try the tool yourself, if there is one.
- **Rumours**: things people are saying that aren't confirmed yet.

Want more on something? Reply **"explain that"** to any item and your bot will break it down in plain words. For meanings of common AI words, see [docs/glossary.md](docs/glossary.md).

## What's inside

```
latest-in-ai/
├── README.md                     you are here
├── AGENTS.md                     full setup instructions for your Grok Bot
├── INSTALL.md                    step by step install for your Grok Bot
├── PROMPT.md                     one-off prompt to try it without installing
├── CHANGELOG.md                  version history
├── LICENSE                       MIT
├── skills/
│   ├── latest-in-ai/             the main daily digest skill
│   ├── latest-in-ai-breaking/    quick breaking-news check, quiet unless something big happens
│   └── latest-in-ai-weekly/      weekly roundup
├── config/
│   ├── settings.example.json     your preferences: timezone, times, topics, limits
│   ├── schemas/                  JSON schemas for settings and the seen log
│   └── sources/                  public source lists: X, Reddit, YouTube, Instagram, official, security
├── prompts/                      setup, daily, breaking, try it now, weekly
├── routines/                     daily morning, breaking alerts, weekly roundup
├── examples/                     example output (placeholders, clearly labelled)
├── docs/                         glossary, scoring, dedupe, output format, FAQ, privacy, troubleshooting
├── scripts/                      validate_config.py and check_repo.py (no secrets needed)
└── state/                        seen log so stories don't repeat
```

## Quick install

1. Send this repo to your Grok Bot, as the GitHub link (https://github.com/sammythompson123/latest-in-ai), a zip or a folder.
2. Say: "Set this up for me." Or paste the setup prompt from [prompts/setup.md](prompts/setup.md).
3. Check the test digest it shows you.
4. Your bot sets up the daily morning digest at 8am your time, then asks once if you also want breaking alerts or the weekly roundup.

Full steps, including a manual option, are in [INSTALL.md](INSTALL.md).

Just want to try it once? Paste the prompt in [PROMPT.md](PROMPT.md).

## Routines

**Daily morning digest (the default).** It runs the Latest in AI skill each morning and sends the digest to your chat with your bot. If a day was missed, it covers the last 48 hours. Setup creates this for you. See [routines/daily-morning.md](routines/daily-morning.md).

Your bot asks once whether you also want either of these:

- **Breaking alerts** at 07:00, 10:00, 13:00, 16:00 and 19:00 your time, which stay silent unless a major model launches or a serious security issue lands. See [routines/breaking-alerts.md](routines/breaking-alerts.md).
- **Weekly roundup** on Sunday afternoon, ending with one thing to learn that week. See [routines/weekly-roundup.md](routines/weekly-roundup.md).

## What it needs

| Need | Required? | Notes |
| --- | --- | --- |
| X public search | Yes | For public posts and official lab accounts. |
| Web search | Yes | For official blogs, changelogs, release notes and as the fallback for everything else. |
| Treg | Optional | Easier Reddit, YouTube and Instagram reading. Free endpoints only. Falls back to web search. |
| Python 3 | Optional | Only for the helper scripts. No packages to install. Setup skips the check if it isn't there. |
| git | Optional | Only for cloning. If it isn't there, your bot downloads the zip instead. |

## How it works

1. **Window**: last 24 hours, or 48 if a day was missed.
2. **Gather**: public X search and official accounts, core subreddits, YouTube channels by channel id, public Instagram accounts, official blogs, changelogs, GitHub releases and security advisories.
3. **Filter**: keep what's new, real and useful to people using or building with AI. Cut politics, culture wars, crypto shilling and hype.
4. **Score**: importance, usefulness, source trust and freshness, minus hype. See [docs/scoring-and-ranking.md](docs/scoring-and-ranking.md).
5. **Dedupe**: merge the same story across platforms and skip what you were already told, unless there's a real update. See [docs/dedupe-rules.md](docs/dedupe-rules.md).
6. **Write**: short and sharp, casual voice, plain words, with source and try-it links. See [docs/output-format.md](docs/output-format.md).
7. **Remember**: log what was reported, and which AI words were explained, in `state/seen.json`.

## Sources

All sources are public and listed in [config/sources/](config/sources/README.md). You can add, remove or mute any of them.

## Privacy

This repo only lists public sources. It doesn't contain anyone's personal account lists, feeds or private data. The skills only read public posts and pages and report back to you in your own chat. See [docs/privacy.md](docs/privacy.md).

## Troubleshooting

See [docs/troubleshooting.md](docs/troubleshooting.md) and [docs/faq.md](docs/faq.md).

## License

MIT. Copyright (c) 2026 Sam Thompson, Attua. See [LICENSE](LICENSE).
