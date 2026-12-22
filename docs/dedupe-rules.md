# Dedupe rules

The same story often shows up on X, Reddit, YouTube and Instagram within hours. These rules keep each story to one slot and stop repeats across days.

## Within one run

1. **Same story, many posts**: group posts about the same launch, release or incident into one item.
2. **Pick the best link**: official announcement or changelog first, then the official account's post, then a reputable news article, then a creator explainer.
3. **Keep a good explainer**: if a creator video or post explains the story well, you can add it as a second link labelled "Explainer".
4. **Updates inside the window**: if a story developed during the window (for example launched, then got pricing), report the latest state once.
5. **Different angles**: two products from the same company launched on the same day are separate items only if each matters on its own.

## Across runs (the seen log)

The bot keeps `state/seen.json` (shape in `config/schemas/seen.schema.json`).

- Before writing, compare each candidate with the log by story key, links and title.
- **Already reported, nothing new**: skip it.
- **Already reported, real update**: include it, start the headline with "Update:", and say what changed in a few words.
- **Rumour now confirmed**: include it as confirmed and say it was previously a rumour.
- **Flagged by a breaking alert**: in the daily digest, either skip it or give it one line starting "Already flagged:".
- **Weekly roundup**: repeats are fine here, because it's a summary of the week.

## Story keys

Use a short, stable key: company, product, and what happened, in lowercase with hyphens. For example `example-lab-new-model-launch`. Use the same key when the story shows up again.

## Clean up

Drop log entries older than 14 days. Keep the file small. Keep `explained_terms`, the list of AI words already explained, so "New word" notes don't repeat.
