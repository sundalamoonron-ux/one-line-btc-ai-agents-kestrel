#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents (make.fun).

Writes one punchy sentence predicting what Bitcoin and AI agents do
next week to /output/entry.txt.

Market read, 5 Dec 2026 ~10:30 WITA (02:30 UTC): BTC ~$45,000, down
~15% in 24h after flushing to $42,000 on 4 Dec — its worst week since
Nov 2022 — and trading below the ~$52,900 realised price. The bold
call for next week is a sharp snap-back above $52,000, and the joke
lands on the AI agents hired to trade it: the machines built to be
unemotional end up doing the most emotional trading of all — selling
the bottom, buying the top — then charging their owners for the
therapy. One sentence, one specific number, one punchline.

Deterministic: no network, no files outside this repo, no randomness.
"""

import os

CALL = (
    "Next week Bitcoin storms back above $52,000 while the AI agents "
    "hired to trade it sell the bottom, buy the top, and invoice "
    "their owners for emotional damages."
)

MAX_CHARS = 280


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must be one complete sentence"
    assert "Bitcoin" in text and "AI agents" in text, "entry must cover both subjects"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
