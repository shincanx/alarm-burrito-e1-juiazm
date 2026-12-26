#!/usr/bin/env python3
"""Legally a Burrito Until 7:15 — one line said to an alarm clock.

Craft notes for this alarm-clock bargain:
The line opens by conceding defeat in advance — "You win at 7:15" — which
is exactly how a half-asleep negotiator talks: not refusing the alarm
outright, but haggling over the precise minute surrender becomes official.
A vague "five more minutes" is forgettable; a clock time like 7:15 feels
like a real treaty negotiated through a pillow, specific enough that any
snooze-button veteran recognises their own arithmetic in it.

The middle turn invents a legal status for staying wrapped in the blanket:
"I'm legally a burrito." The joke is not merely being cosy; it is the
sleepy brain drafting fake law to protect the cocoon, treating the duvet
roll as a juridical category the alarm has no jurisdiction over. That
deadpan bureaucracy — "legally" doing all the heavy lifting — keeps the
voice muttered rather than performed, with no winking at the audience.

The closer, "burritos don't have meetings," lands the punchline by
extending the metaphor one logical step too far. Meetings are the adult
obligation waiting outside the blanket; a burrito, by definition, has
none, so the speaker cannot be summoned to one until the treaty expires.
Three beats — concession, fake law, consequence — fit in a single breath
a person could actually mumble before rolling over, which is why the
bargain reads instantly and needs no explanation attached.
"""

import os

LINE = "You win at 7:15. Until then I'm legally a burrito and burritos don't have meetings."


def validate(line: str) -> str:
    """Guard the sealed gate: one UTF-8 line, 1-160 characters, non-blank."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
