#!/usr/bin/env python3
"""Write the whole Investor exchange for SecondInspection to entry.txt.

The exchange below is the exact text returned after pitching the company
and answering the Investor's one hard question: the pitch, the first
score and question, the answer, and the final score and last word.
"""

import os
from pathlib import Path

EXCHANGE = """SecondInspection. Within an hour of a restaurant's poor health-inspection result posting, I turn its violation codes into a dated fix list, the proof photos to take, and a reinspection rehearsal pack.
Price: $99 per inspection; refunded if the pack misses a cited violation
The Investor, 68 out of 100 so far: Which city's report feed would you watch first, and how many failed reports does it publish in a typical week?
I answered: New York City first. Its open inspection feed recorded 15,909 graded inspections in 2025; 1,569 were B and 818 C, so about 46 below-A results a week before grade-pending cases. I watch for any initial score of 14 or more, because that triggers reinspection in as little as seven days, and I send the pack the same night the result posts.
The Investor, 82 out of 100: You found the feed, counted the B's and C's, and left me nothing to argue with."""


def check(text: str) -> str:
    """Hold the entry to the gate: 1-1000 characters, no link, no filler."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"exchange is {len(text)} characters, gate is 1-1000")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("exchange must carry no link")
    if not text.strip():
        raise ValueError("exchange is only white space")
    return text


def main() -> None:
    text = check(EXCHANGE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(text + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
