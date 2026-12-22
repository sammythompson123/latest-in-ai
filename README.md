# Latest in AI

**Personal agent: start with [AGENTS.md](AGENTS.md).** It walks you through the full setup, including saving the skills, settings, a test run and the routines.


Your Grok Bot pulls the latest AI and tech news for you, so you don't have to scroll X, Reddit, YouTube and Instagram yourself.

Every day it looks for new model releases, coding agents and dev tools, video and creative AI launches, and serious security issues. It keeps only what matters, tells you what each thing is and why it matters if you build with AI, and gives you the source link plus a link to try it. It skips politics, culture wars, crypto shilling and hype, and it labels rumours as rumours.

Research only. Nothing here posts, emails or messages anyone.

## What's inside

```
latest-in-ai/
├── README.md                     you are here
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
├── docs/                         scoring, dedupe, output format, FAQ, privacy, troubleshooting
├── scripts/                      validate_config.py and check_repo.py (no secrets needed)
└── state/                        seen log so stories don't repeat
```

## Quick install

1. Send this repo (zip or folder) to your Grok Bot.
2. Paste the setup prompt from [prompts/setup.md](prompts/setup.md).
3. Check the test digest it shows you.
4. Say: "Run Latest in AI every morning at 8am my time."

Full steps, including a manual option, are in [INSTALL.md](INSTALL.md).

Just want to try it once? Paste the prompt in [PROMPT.md](PROMPT.md).

## Daily routine

The daily routine runs the Latest in AI skill each morning and sends the digest to your chat with your bot. If a day was missed, it covers the last 48 hours. See [routines/daily-morning.md](routines/daily-morning.md).

Optional:

- **Breaking alerts** every few hours, which stay silent unless a major model launches or a serious security issue lands. See [routines/breaking-alerts.md](routines/breaking-alerts.md).
- **Weekly roundup** on Sunday afternoon. See [routines/weekly-roundup.md](routines/weekly-roundup.md).

## What it needs

| Need | Required? | Notes |
| --- | --- | --- |
| X public search | Yes | For public posts and official lab accounts. |
| Web search | Yes | For official blogs, changelogs, release notes and as the fallback for everything else. |
| Treg | Optional | Easier Reddit, YouTube and Instagram reading. Free endpoints only. Falls back to web search. |
| Python 3 | Optional | Only for the helper scripts. No packages to install. |

## How it works

1. **Window**: last 24 hours, or 48 if a day was missed.
2. **Gather**: public X search and official accounts, core subreddits, YouTube channels by channel id, public Instagram accounts, official blogs, changelogs, GitHub releases and security advisories.
3. **Filter**: keep what's new, real and useful to builders. Cut politics, culture wars, crypto shilling and hype.
4. **Score**: importance, usefulness, source trust and freshness, minus hype. See [docs/scoring-and-ranking.md](docs/scoring-and-ranking.md).
5. **Dedupe**: merge the same story across platforms and skip what you were already told, unless there's a real update. See [docs/dedupe-rules.md](docs/dedupe-rules.md).
6. **Write**: short and sharp, casual voice, with source and try-it links. See [docs/output-format.md](docs/output-format.md).
7. **Remember**: log what was reported in `state/seen.json`.

## Sources

All sources are public and listed in [config/sources/](config/sources/README.md). You can add, remove or mute any of them.

## Privacy

This repo only lists public sources. It doesn't contain anyone's personal account lists, feeds or private data. The skills only read public posts and pages and report back to you in your own chat. See [docs/privacy.md](docs/privacy.md).

## Troubleshooting

See [docs/troubleshooting.md](docs/troubleshooting.md) and [docs/faq.md](docs/faq.md).

## License

MIT. See [LICENSE](LICENSE).
