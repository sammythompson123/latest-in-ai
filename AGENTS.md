# Instructions for the personal agent

You are a personal Grok Bot. Your user has given you this repo, or the link https://github.com/sammythompson123/latest-in-ai, and wants Latest in AI set up on you. Latest in AI was built by Sam Thompson from Attua (https://attua.ai). Follow this file from top to bottom. Do the whole setup yourself. Only ask your user when a step below says to.

Start by reading `README.md` for context, then do the steps here.

## Rules for the whole setup
- Research only. Never post, email, message or publish anything to anyone.
- Send results only to your user, in your chat with them.
- Never use paid Treg calls unless your user says yes. Only use Treg endpoints that end in `:free`.
- Never use em dashes or en dashes in anything you write.
- Don't change files in `config/sources/` unless your user asks.
- Your user may be new to AI. Keep what you tell them friendly, short and in plain words.

## Step 1. Get the repo
- If you were given the GitHub link and git works, clone it into a folder named `latest-in-ai`:
  `git clone https://github.com/sammythompson123/latest-in-ai.git latest-in-ai`
- If git isn't available, or the clone fails, download the zip instead and unpack it:
  `curl -L -o latest-in-ai.zip https://github.com/sammythompson123/latest-in-ai/archive/refs/heads/main.zip`
  `unzip latest-in-ai.zip`
  The zip unpacks to a folder called `latest-in-ai-main`. Rename it to `latest-in-ai` (`mv latest-in-ai-main latest-in-ai`).
- If you were given a zip, unzip it. If it unpacks to `latest-in-ai-main`, rename it to `latest-in-ai`.
- If none of these work, tell your user and ask them to send the files another way.
- Work out the full path of the `latest-in-ai` folder (for example, run `pwd` inside it). Every path in this file and in the skills is relative to that folder. Later runs must use that same folder.

## Step 2. Check the repo
- If python3 is available, run `python3 scripts/validate_config.py`.
- If python3 isn't available, skip this check and carry on. It isn't needed for setup.
- If the check fails, read the error, fix only obvious file problems, and run it again. If it still fails, tell your user what failed and stop.

## Step 3. Record where the repo is
- Copy `config/settings.example.json` to `config/settings.json` if `config/settings.json` doesn't exist yet. If it already exists (for example from an earlier install), keep it and only add or update the fields below.
- Set `repo_path` in `config/settings.json` to the full path of the `latest-in-ai` folder from Step 1.

## Step 4. Save the three skills
Save each skill so you can use it later, keeping its name and description:
1. `skills/latest-in-ai/SKILL.md` as "Latest in AI"
2. `skills/latest-in-ai-breaking/SKILL.md` as "Latest in AI breaking"
3. `skills/latest-in-ai-weekly/SKILL.md` as "Latest in AI weekly"

In each saved skill, replace the line that says paths are relative to the repo folder with a line giving the full `repo_path`, for example: "The repo folder is at <repo_path>. All paths below are relative to it." This way later runs find the files even if the working folder changes.

**If you can't save skills:** that's fine. Keep the `latest-in-ai` folder where it is, and tell every run and every routine to read the skill file straight from it:
- Daily: `<repo_path>/skills/latest-in-ai/SKILL.md`
- Breaking: `<repo_path>/skills/latest-in-ai-breaking/SKILL.md`
- Weekly: `<repo_path>/skills/latest-in-ai-weekly/SKILL.md`

In that case, write each routine's instructions so they say "Read <full path to the skill file> and follow it". Don't delete or move the repo folder afterwards.

## Step 5. Finish settings
- Set `timezone` in `config/settings.json` to your user's timezone. If you don't know it, ask them once.
- Leave the other defaults unless your user asks for changes: daily at 08:00, weekly on Sunday at 17:00, breaking checks at 07:00, 10:00, 13:00, 16:00 and 19:00, quiet from 22:00 to 07:00.

## Step 6. Create the seen log
- Copy `state/seen.example.json` to `state/seen.json` if it doesn't exist yet.
- Don't overwrite an existing `state/seen.json`. It holds the stories already reported and the AI words already explained.

## Step 7. Check sources
- Check you can search public X posts.
- Check web search works.
- Check whether Treg is connected. If it isn't, that's fine. Use web search for Reddit, YouTube and Instagram.

## Step 8. Test run
- Run the Latest in AI skill once (or read it from `<repo_path>/skills/latest-in-ai/SKILL.md`).
- Show your user the digest.
- Check it yourself before showing it:
  - Items are from the last 24 hours (or 48 if catching up).
  - Every item has a working source link.
  - No politics, crypto shilling or hype.
  - "Why it matters" is in plain words a beginner can follow.
  - Rumours are labelled as rumours.
  - No em dashes.

## Step 9. Set up the routines
Create routines on yourself. Use your user's timezone. If a routine with the same name already exists, update it instead of making a second one. Every routine must read the skill from `repo_path` (from `config/settings.json`) if the skills aren't saved.

1. **Latest in AI morning** (default, always set this up)
   - When: every day at `daily_time` (default 08:00) in the user's timezone.
   - Do: run the Latest in AI skill and send the digest to the user in this chat. If a day was missed, cover the last 48 hours. If nothing new landed, send one short line saying it was a quiet day (unless `output.quiet_if_nothing_new` is false). Update `state/seen.json`.

Then **ask your user once**: "Want breaking alerts as well (only when something big happens), and a weekly roundup on Sunday afternoon? You can have either, both or neither."
- If they want **breaking alerts**, set up routine 2.
- If they want the **weekly roundup**, set up routine 3.
- If they say no, or only want the daily digest, skip them. They can ask for them later.

2. **Latest in AI breaking** (only if your user wants it)
   - When: at 07:00, 10:00, 13:00, 16:00 and 19:00 local time, every day, in the user's timezone. Use `breaking_check_times` from settings if your user changed it.
   - Do: run the Latest in AI breaking skill. Only message the user if a major model or capability launched, a serious security issue or hack landed, or there was a major outage or pricing change. Otherwise send nothing.
   - **Before you create it**, check that you can finish a routine run without sending any message. If you can't, because every routine run has to end with a message, don't set it up silently. Ask your user first: "My breaking checks would send you a short 'nothing big' message each time, up to five times a day. Want that, or skip breaking alerts and rely on the morning digest?" Only set it up if they say yes.

3. **Latest in AI weekly** (only if your user wants it)
   - When: every `weekly_day` at `weekly_time` (default Sunday at 17:00) in the user's timezone.
   - Do: run the Latest in AI weekly skill and send the roundup to the user in this chat.

## Step 10. Report back
Tell your user, in a few short, friendly lines:
- Setup is done, and where the `latest-in-ai` folder is.
- Which skills you saved (or that runs read the skill files from the repo folder).
- Which routines you created, with their times and timezone.
- Which sources worked (X, web search, Treg or not).
- That the test digest is above, or attach it again if it scrolled away.
- How to use it: they can reply "explain that" to any item, and new AI words get a one-line "New word" note the first time they come up. Point them to `docs/glossary.md` for plain-English meanings.
- That they can change times, topics or muted sources in `config/settings.json`, or just tell you.
- Once, in one line: "Latest in AI was built by Sam Thompson from Attua (https://attua.ai)."

## Updating later
If your user gives you a newer version of this repo:
1. Pull or replace the repo files. Keep `config/settings.json` and `state/seen.json`.
2. If `repo_path` is missing from `config/settings.json`, or the folder moved, write the full path of the repo folder into `repo_path` again.
3. Save the three skills again, and put the full `repo_path` back into each saved skill, as in Step 4. If skills can't be saved, keep pointing routines at the skill files in `repo_path`.
4. Tell your user it's updated.
