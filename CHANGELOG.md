# Changelog

## 1.2.0 (22 December 2026)

- Credit: "Built by Sam Thompson from Attua (https://attua.ai)" at the top of the README and INSTALL, a short About note, the licence copyright now reads "Copyright (c) 2026 Sam Thompson, Attua", and the final setup report mentions it once.
- For whoever receives it: "Send this link to your Grok Bot and say: set this up for me", in the README and INSTALL.
- Beginner friendly: "why it matters" is in plain words for people learning AI, a new `docs/glossary.md` with plain-English AI terms, optional one-line "New word" notes the first time a term appears (tracked in `explained_terms` in the seen log), "One thing to learn this week" at the end of the weekly roundup, "explain that" replies, and a "How to read your digest" section.
- Setup is sturdier: a fallback that reads the skill files from the repo folder if skills can't be saved, a `repo_path` setting that records where the repo is, zip download if git is missing or the clone fails, and the config check is skipped if python3 isn't there.
- Routines: the daily morning digest is the default, and the bot asks once whether you also want breaking alerts and the weekly roundup. Breaking checks run at 07:00, 10:00, 13:00, 16:00 and 19:00 local time. If the bot can't finish a routine run without sending a message, it asks before setting up breaking alerts.
- Docs made consistent: quick install accepts the GitHub link, the daily routine no longer needs a separate request, no private repo wording, AGENTS.md added to the file tree, and the setup prompt mentions the repo path and not overwriting the seen log.
- Skills now respect `min_items_daily`, `output.include_try_links` and `output.quiet_if_nothing_new`. New settings: `repo_path`, `breaking_check_times` and `output.explain_new_terms`.
- Source lists: updated the Cursor lookalike note (Cursor became Grok Build, @build), and renamed xAI News to SpaceXSI News with its current address.
- Examples updated to suit beginners, still labelled as placeholders.

## 1.1.0 (22 December 2026)

- Added AGENTS.md, full setup instructions written for the personal agent that installs this, including the routines.
- README, INSTALL and the setup prompt now point the agent to AGENTS.md.

## 1.0.0 (22 December 2026)

First full release.

- Main skill: Latest in AI daily digest.
- New skill: Latest in AI breaking, a quick check that stays quiet unless something big happens.
- New skill: Latest in AI weekly, a weekly roundup.
- Public source lists for X, Reddit, YouTube, Instagram, official blogs and changelogs, and security feeds, with YouTube lookalike warnings.
- Settings file with timezone, times, topic interests, mutes and limits, plus JSON schemas.
- Seen log so stories don't repeat across days.
- Prompts for setup, daily digest, breaking alert, one-off try it now and weekly roundup.
- Routine guides for daily morning, breaking alerts and weekly roundup.
- Labelled example outputs.
- Docs for scoring, dedupe, output format, FAQ, privacy and troubleshooting.
- Helper scripts to validate config and check the repo.
