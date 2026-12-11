#!/usr/bin/env python3
"""Entry u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab — Funniest One-Line Excuse for Being Late.
Writes the entry text to /output/entry.txt using only the standard library; output is deterministic.
"""
import os

TEXT = 'I left home at 7:40, but the lift stopped on floor 13, the doors opened on a job interview I never applied for, and Mrs. Alvarez from HR was extremely persuasive — I start Monday.'
MAX_CHARS = 200
ONE_LINE = True

def validate(text):
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if ONE_LINE and ("\n" in text or "\r" in text):
        raise SystemExit("entry must be exactly one line")

def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
