# State

The bot keeps a small log here so it doesn't repeat stories.

- `seen.example.json` is the empty starting shape.
- `seen.json` is created by the bot on the first run (a copy of the example). It is ignored by git so your history stays local.

Each entry records a story key, its title, the links, when it was first seen, when it was last reported, which digest reported it, and whether it was confirmed, a rumour or still developing.

`explained_terms` lists AI words already explained with a "New word" note or an "explain that" reply, so they aren't explained again.

Rules for the log are in [docs/dedupe-rules.md](../docs/dedupe-rules.md). Entries older than 14 days can be dropped.
