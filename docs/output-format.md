# Output format

## Daily digest

```
Latest in AI, <day date>

1. <Headline>
What it is: <one or two plain sentences>
Why it matters: <one sentence for someone building with AI>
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
- **Why it matters**: for someone who builds with AI. Think "you can now...", "this means...", "check your...".
- **Source**: a link you actually opened. Prefer the official page.
- **Try it**: only if there's a real page to try, sign up or download. Leave the line out otherwise.
- **Rumours**: separate section, clearly labelled. Leave it out if empty or if `include_rumour_section` is false.
- **Length**: up to 8 items by default. Shorter is better.
- **Quiet day**: one line, for example "Quiet day, nothing new worth your time since yesterday."

## Breaking alert

```
Breaking in AI
<Headline>
What happened: <one or two sentences>
Why it matters: <one sentence>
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
```

## Voice and style

- Casual, everyday voice, like a mate who's across AI telling you what's new.
- Short sentences. No filler intros or outros.
- No em dashes or en dashes anywhere. Use commas, full stops, colons or brackets instead.
- Security items: what's affected, how serious, what to do. Never exploit steps.
- Links as plain URLs or markdown links, whichever your chat shows best.
