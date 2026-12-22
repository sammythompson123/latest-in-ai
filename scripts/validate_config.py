#!/usr/bin/env python3
"""Check the Latest in AI config files.

Uses only the Python standard library. No secrets, no network.

Checks:
- every JSON file under config/, state/ and examples parses
- source list entries have the fields they need
- YouTube channel ids look like channel ids (start with UC, 24 characters)
- Treg endpoint ids end in :free
- settings.json (if present) has sensible values
- no em dashes or en dashes in repo text files
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []
warnings = []


def load(rel):
    path = ROOT / rel
    if not path.exists():
        errors.append(f"{rel}: missing")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        errors.append(f"{rel}: invalid JSON at line {e.lineno}: {e.msg}")
        return None


def need(obj, keys, where):
    for k in keys:
        if k not in obj:
            errors.append(f"{where}: missing '{k}'")


def check_treg(data, rel):
    treg = data.get("treg", {})
    ep = treg.get("endpoint_id", "")
    if ep and not ep.endswith(":free"):
        errors.append(f"{rel}: treg endpoint '{ep}' does not end in :free")


def main():
    # Parse every JSON file
    for path in sorted(ROOT.rglob("*.json")):
        rel = path.relative_to(ROOT)
        if ".git" in rel.parts:
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{rel}: invalid JSON at line {e.lineno}: {e.msg}")

    x = load("config/sources/x.json")
    if x:
        groups = x.get("account_groups", {})
        if not groups:
            errors.append("config/sources/x.json: no account_groups")
        seen = set()
        for gname, group in groups.items():
            for acc in group.get("accounts", []):
                need(acc, ["handle", "name"], f"config/sources/x.json {gname}")
                h = acc.get("handle", "").lower()
                if h in seen:
                    warnings.append(f"config/sources/x.json: duplicate handle {acc.get('handle')}")
                seen.add(h)
        for kind in ("daily", "breaking"):
            if not x.get("queries", {}).get(kind):
                errors.append(f"config/sources/x.json: no {kind} queries")
        for q in x.get("queries", {}).get("breaking", []):
            if len(q.get("query", "")) > 512:
                warnings.append(f"config/sources/x.json: breaking query '{q.get('id')}' is long ({len(q['query'])} chars)")

    r = load("config/sources/reddit.json")
    if r:
        check_treg(r, "config/sources/reddit.json")
        for s in r.get("subreddits", []):
            need(s, ["name", "priority"], "config/sources/reddit.json")

    y = load("config/sources/youtube.json")
    if y:
        check_treg(y, "config/sources/youtube.json")
        ids = set()
        for c in y.get("channels", []):
            need(c, ["name", "channel_id"], "config/sources/youtube.json")
            cid = c.get("channel_id", "")
            if not re.fullmatch(r"UC[A-Za-z0-9_-]{22}", cid):
                errors.append(f"config/sources/youtube.json: bad channel_id for {c.get('name')}: {cid}")
            if cid in ids:
                errors.append(f"config/sources/youtube.json: duplicate channel_id {cid}")
            ids.add(cid)
        if not y.get("lookalike_warnings"):
            warnings.append("config/sources/youtube.json: no lookalike_warnings")

    i = load("config/sources/instagram.json")
    if i:
        check_treg(i, "config/sources/instagram.json")
        for a in i.get("accounts", []):
            need(a, ["username", "priority"], "config/sources/instagram.json")

    o = load("config/sources/official.json")
    if o:
        for section in ("blogs_and_news", "changelogs_and_release_notes"):
            for item in o.get(section, []):
                need(item, ["name", "url"], f"config/sources/official.json {section}")
                if not item.get("url", "").startswith("https://"):
                    warnings.append(f"config/sources/official.json: non-https url {item.get('url')}")

    s = load("config/sources/security.json")
    if s:
        for section in ("advisories_and_databases", "news_sites"):
            for item in s.get(section, []):
                need(item, ["name", "url"], f"config/sources/security.json {section}")

    settings_path = ROOT / "config/settings.json"
    settings = load("config/settings.json") if settings_path.exists() else load("config/settings.example.json")
    if settings:
        for key in ("daily_time", "weekly_time"):
            v = settings.get(key)
            if v and not re.fullmatch(r"([01][0-9]|2[0-3]):[0-5][0-9]", v):
                errors.append(f"settings: {key} should look like HH:MM, got {v}")
        for key in ("max_items_daily", "max_items_weekly", "window_hours"):
            v = settings.get(key)
            if v is not None and (not isinstance(v, int) or v < 1):
                errors.append(f"settings: {key} should be a positive whole number")
        for topic, level in settings.get("interests", {}).items():
            if level not in ("high", "medium", "low", "off"):
                errors.append(f"settings: interests.{topic} should be high, medium, low or off")
        if settings.get("delivery", "reply_in_chat_only") != "reply_in_chat_only":
            errors.append("settings: delivery must stay reply_in_chat_only")
        if settings.get("treg", {}).get("free_endpoints_only") is False:
            warnings.append("settings: free_endpoints_only is false; paid calls still need a yes from you")

    # Dash check
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix.lower() not in (".md", ".json", ".py", ".txt", ".yml", ".yaml") and path.name != ".gitignore":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for ch, label in (("\u2014", "em dash"), ("\u2013", "en dash")):
            if ch in text:
                errors.append(f"{path.relative_to(ROOT)}: contains an {label}")

    for w in warnings:
        print("warning:", w)
    if errors:
        for e in errors:
            print("error:", e)
        print(f"\n{len(errors)} error(s) found.")
        return 1
    print("All config checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
