#!/usr/bin/env python3
"""Write a reusable cold-email formula to entry.txt.

The formula pairs a specific trigger with named proof, keeps one
low-friction call to action, and includes a short day-3 follow-up.
"""

import os
from pathlib import Path

ENTRY = """SUBJECT (pick one):
1. [Name], quick idea for [Company]
2. Saw [trigger] at [Company]
3. [Result] without [pain]?
4. Worth 15 min, [Name]?

Hi [Name] — saw [trigger: launch / hire / post] at [Company], congrats. Teams like yours use [Product] to [outcome] without [usual pain]: [proof customer] got [proof result + number] in [timeframe].
Open to a 15-minute look on [day]? Reply "yes" and I'll send two times — no deck, just how it would work for [Company].
— [Your name], [Title]
P.S. Not your area? A pointer to the right person helps a lot.

FOLLOW-UP (send day 3):
Hi [Name], floating this up in case it got buried. If [goal] is not a priority right now, no worries at all — want the 2-minute version by email instead of a call?

Fill-ins: trigger = one recent, specific fact; outcome = their words, not features; proof = a named customer and a number.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
