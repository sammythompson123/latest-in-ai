# Output format

## Daily digest

```
Latest in AI, <day date>

1. <Headline>
What it is: <one or two plain sentences>
Why it matters: <one plain sentence for someone learning about or using AI>
New word: <term>: <plain meaning, only the first time this term appears>
Source: <link>
Try it: <link, if there is one>

2. <Headline>
...

Rumours (unconfirmed)
- <headline>: <one line> (<link>)

Heads up: <only if a source was skipped or something went wrong>
```

### Rules

- **Headline**: short, says what happened. Add "Update:" for a real update to an earlier story.
- **What it is**: plain words, no marketing speak.
- **Why it matters**: for someone learning AI and staying up to date, not only builders. Think "you can now...", "this means...", "you'll probably see this in...", "check your...". Use everyday words.
- **New word**: one line explaining an AI term a beginner might not know, only the first time it appears (tracked in `explained_terms` in `state/seen.json`). At most two per digest. Leave it out if `output.explain_new_terms` is false. See [glossary.md](glossary.md).
- **Source**: a link you actually opened. Prefer the official page.
- **Try it**: only if there's a real page to try, sign up or download. Leave the line out otherwise, or if `output.include_try_links` is false.
- **Rumours**: separate section, clearly labelled. Leave it out if empty or if `include_rumour_section` is false.
- **Length**: up to 8 items by default. Shorter is better.
- **Quiet day**: one line, for example "Quiet day, nothing new worth your time since yesterday." If `output.quiet_if_nothing_new` is false, send nothing on a quiet day.
- **Minimum length**: if `min_items_daily` is set above 0 and fewer items score 5 or more, add items scoring 4 until you reach it. Never pad with weak items.
- **"Explain that"**: if the user replies "explain that" to an item, explain it in a few plain sentences using only facts from the source, and give the link again.

## Breaking alert

```
Breaking in AI
<Headline>
What happened: <one or two sentences>
Why it matters: <one plain sentence for someone learning about or using AI>
New word: <term>: <plain meaning, only the first time this term appears>
Source: <link>
Try it: <link, if there is one>
```

Nothing is sent when nothing is breaking.

## Weekly roundup

```
Latest in AI, week of <start date> to <end date>

The big ones
1. ...

Models and labs
- ...

Coding and dev tools
- ...

Video and creative AI
- ...

Security
- ...

Rumours that are still unconfirmed
- ...

Worth trying this week
- ...

One thing to learn this week
<Term or idea>: <one or two plain sentences>
Explainer: <link you actually opened>
```

## Voice and style

- Casual, everyday voice, like a mate who's across AI telling you what's new.
- Short sentences. No filler intros or outros.
- No em dashes or en dashes anywhere. Use commas, full stops, colons or brackets instead.
- Security items: what's affected, how serious, what to do. Never exploit steps.
- Never put opinions in Sam's or Attua's name.
- Links as plain URLs or markdown links, whichever your chat shows best.
