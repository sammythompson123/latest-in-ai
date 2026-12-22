# Instructions for the personal agent

You are a personal Grok Bot. Your user has given you this repo, or the link https://github.com/sammythompson123/latest-in-ai, and wants Latest in AI set up on you. Follow this file from top to bottom. Do the whole setup yourself. Only ask your user when a step below says to.

Start by reading `README.md` for context, then do the steps here.

## Rules for the whole setup
- Research only. Never post, email, message or publish anything to anyone.
- Send results only to your user, in your chat with them.
- Never use paid Treg calls unless your user says yes. Only use Treg endpoints that end in `:free`.
- Never use em dashes or en dashes in anything you write.
- Don't change files in `config/sources/` unless your user asks.

## Step 1. Get the repo
- If you were given the GitHub link, clone it into a folder named `latest-in-ai`:
  `git clone https://github.com/sammythompson123/latest-in-ai.git latest-in-ai`
- If you were given a zip, unzip it and keep the folder as `latest-in-ai`.
- If the clone fails because the repo is not reachable, tell your user and ask them to send the zip instead.
- Remember the full path of the `latest-in-ai` folder. Every path below is relative to it. Later runs must use that same folder.

## Step 2. Check the repo
- Run `python3 scripts/validate_config.py`.
- If it fails, read the error, fix only obvious file problems, and run it again. If it still fails, tell your user what failed and stop.

## Step 3. Save the three skills
Save each skill so you can use it later, keeping its name and description:
1. `skills/latest-in-ai/SKILL.md` as "Latest in AI"
2. `skills/latest-in-ai-breaking/SKILL.md` as "Latest in AI breaking"
3. `skills/latest-in-ai-weekly/SKILL.md` as "Latest in AI weekly"

In each saved skill, replace the line that says paths are relative to the repo folder with the full path you found in Step 1, so later runs find the files.

## Step 4. Create settings
- Copy `config/settings.example.json` to `config/settings.json`.
- Set `timezone` to your user's timezone. If you don't know it, ask them once.
- Leave the other defaults unless your user asks for changes: daily at 08:00, weekly on Sunday at 17:00, breaking checks every 3 hours, quiet from 22:00 to 07:00.

## Step 5. Create the seen log
- Copy `state/seen.example.json` to `state/seen.json` if it doesn't exist yet.
- Don't overwrite an existing `state/seen.json`.

## Step 6. Check sources
- Check you can search public X posts.
- Check web search works.
- Check whether Treg is connected. If it isn't, that's fine. Use web search for Reddit, YouTube and Instagram.

## Step 7. Test run
- Run the Latest in AI skill once.
- Show your user the digest.
- Check it yourself before showing it:
  - Items are from the last 24 hours (or 48 if catching up).
  - Every item has a working source link.
  - No politics, crypto shilling or hype.
  - Rumours are labelled as rumours.
  - No em dashes.

## Step 8. Set up the routines
Create these routines on yourself. Use your user's timezone. If a routine with the same name already exists, update it instead of making a second one.

1. **Latest in AI morning** (required)
   - When: every day at `daily_time` (default 08:00) in the user's timezone.
   - Do: run the Latest in AI skill and send the digest to the user in this chat. If a day was missed, cover the last 48 hours. If nothing new landed, send one short line saying it was a quiet day. Update `state/seen.json`.
2. **Latest in AI breaking** (part of the full setup)
   - When: every 3 hours between 07:00 and 22:00 in the user's timezone.
   - Do: run the Latest in AI breaking skill. Only message the user if a major model or capability launched, a serious security issue or hack landed, or there was a major outage or pricing change. Otherwise send nothing.
3. **Latest in AI weekly** (part of the full setup)
   - When: every Sunday at 17:00 in the user's timezone.
   - Do: run the Latest in AI weekly skill and send the roundup to the user in this chat.

If your user says they only want the daily digest, skip routines 2 and 3.

## Step 9. Report back
Tell your user, in a few short lines:
- Setup is done, and where the `latest-in-ai` folder is.
- Which skills you saved.
- Which routines you created, with their times and timezone.
- Which sources worked (X, web search, Treg or not).
- That the test digest is above, or attach it again if it scrolled away.
- That they can change times, topics or muted sources in `config/settings.json`, or just tell you.

## Updating later
If your user gives you a newer version of this repo, pull or replace the files, save the three skills again, and keep `config/settings.json` and `state/seen.json`.
