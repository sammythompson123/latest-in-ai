#!/usr/bin/env python3
"""Repo hygiene check for Latest in AI.

Uses only the Python standard library. Lists the file tree, then fails if any
text file contains an em dash, an en dash, or one of the private terms passed
with --deny (so private setup details are never shipped by accident).

Usage:
  python3 scripts/check_repo.py
  python3 scripts/check_repo.py --deny "some-private-word" --deny "another"
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT_SUFFIXES = {".md", ".json", ".py", ".txt", ".yml", ".yaml"}
DASHES = {"\u2014": "em dash", "\u2013": "en dash"}


def files():
    out = []
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if any(part in (".git", "__pycache__") for part in rel.parts):
            continue
        if p.is_file():
            out.append(p)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--deny", action="append", default=[], help="term that must not appear (case-insensitive)")
    args = ap.parse_args()

    all_files = files()
    print("Files:")
    for p in all_files:
        print("  " + str(p.relative_to(ROOT)))
    print(f"{len(all_files)} files\n")

    problems = []
    for p in all_files:
        if p.suffix.lower() not in TEXT_SUFFIXES and p.name != ".gitignore":
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        for n, line in enumerate(text.splitlines(), 1):
            for ch, label in DASHES.items():
                if ch in line:
                    problems.append(f"{p.relative_to(ROOT)}:{n}: {label}")
            low = line.lower()
            for term in args.deny:
                if term.lower() in low:
                    problems.append(f"{p.relative_to(ROOT)}:{n}: denied term '{term}'")

    if problems:
        for pr in problems:
            print("problem:", pr)
        print(f"\n{len(problems)} problem(s) found.")
        return 1
    print("No em dashes, en dashes or denied terms found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
