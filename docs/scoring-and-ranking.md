# Scoring and ranking

The goal is a short digest of things that actually matter, not a feed of everything that happened. Each candidate item gets a score, and only the best ones make it in.

## The score

| Factor | Range | What it means |
| --- | --- | --- |
| Importance | 0 to 3 | How big is it? 3 = a flagship model, a major new capability, or a critical security issue. 2 = a notable release or feature. 1 = a small but real update. 0 = noise. |
| Usefulness | 0 to 3 | Does it change what someone using or building with AI can do, use, learn, pay for or needs to secure? 3 = you could use it today. 0 = interesting but no practical effect. |
| Source trust | 0 to 2 | 2 = official source (lab blog, changelog, advisory). 1 = reputable news outlet or a well-known creator with evidence. 0 = leak account, anonymous post, or secondhand claim. |
| Freshness | 0 to 2 | 2 = within the window and not reported before. 1 = within the window but partly known, or a real update to an earlier story. 0 = old news resurfacing. |
| Hype or noise (subtract) | 0 to 2 | 1 = heavy hype, vague claims or engagement bait. 2 = mostly hype with little substance. |

**Total = importance + usefulness + trust + freshness - hype.** Maximum 10.

## Cut-offs

- **5 or more**: include.
- **4**: include only if the digest would otherwise be thin, or it matches one of your `extra_topics`.
- **3 or less**: leave out.
- **Serious security issues** scoring 5 or more always get a slot, even if it bumps a weaker item.
- If `min_items_daily` is set above 0 and fewer items score 5 or more, add items scoring 4, best first, until you reach it. Never add items scoring 3 or less just to fill it.
- Keep at most `max_items_daily` items (default 8).

## Interest weighting

If `interests` in `config/settings.json` sets a category:

- `high`: no change.
- `medium`: subtract 1.
- `low`: subtract 2.
- `off`: leave the category out.

Muted topics and muted sources are always left out.

## Tie breakers

When two items score the same, prefer:

1. The one with an official source.
2. The one you can try today.
3. The newer one.
4. The one from a category not yet in the digest, so the digest stays varied.

## Examples of scoring (made up for illustration)

| Example item | Importance | Usefulness | Trust | Freshness | Hype | Total | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Example: a lab announces a new flagship model on its blog | 3 | 3 | 2 | 2 | 0 | 10 | Include, top |
| Example: a coding agent adds a useful new mode, in its changelog | 2 | 3 | 2 | 2 | 0 | 9 | Include |
| Example: a critical npm supply chain attack reported by security outlets | 3 | 2 | 1 | 2 | 0 | 8 | Include, security slot |
| Example: a leak account claims a model is coming "soon" | 1 | 1 | 0 | 2 | 1 | 3 | Leave out, or rumour section if others confirm chatter |
| Example: a motivational thread about "AI changing everything" | 0 | 0 | 0 | 2 | 2 | 0 | Leave out |
