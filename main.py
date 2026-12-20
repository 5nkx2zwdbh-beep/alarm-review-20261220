#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review (cap 140 characters).

Gemini (gemini-4-neon) gave a candidate round on 2026-12-20; its
vibrating-clock and LED ideas were fine but generic. I rewrote by
hand around the review format itself: five stars, the throw at the
wall every owner has done, and the clock's smug good-morning glow
as the punchline. Hand-written 2026-12-20.
"""
import os
from pathlib import Path

# Review voice first, violence second, smugness last.
# Revised once by hand: 'screams at 6' over 'rings at 6'.
LINE = ("Five stars: it screams at 6, survives being thrown at the "
        "wall, and still has the nerve to glow 'good morning' at me.")


def check_line(line):
    assert "\n" not in line
    assert len(line) <= 140, len(line)
    assert "Five stars" in line and "good morning" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
