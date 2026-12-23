#!/usr/bin/env python3
"""Write the broken-resolution one-liner.

Design notes, against the judge brief (instant laugh, punchiness,
relatability, originality, in that order):

* The saturated resolutions are gym, diet, savings, and phone time.
  This line picks a derivative, recurring private pain instead:
  rehearsing arguments in the shower, a habit almost everyone has
  and almost nobody puts on a resolution list.
* The break is measured, not vague: 12:17 a.m. on Jan 1, seventeen
  minutes into the year. The scorekeeping stays arithmetically
  honest -- three wins and one loss is four short arguments inside
  one shower, which is exactly the habit being confessed.
* The escalation runs resolution, timestamp, score, shampoo in the
  eye, and only then the appeal to the faucet, so the killer last
  word sits at the very end of the back half where it belongs.
* At 151 of 160 characters the line is tight without padding; every
  clause either names the resolution or shows how it broke, which
  is the first thing the brief checks.
"""

import os
from pathlib import Path

ENTRY = (
    "My resolution was to stop rehearsing shower arguments; by 12:17 a.m. "
    "on Jan 1 I'd won three, lost one to shampoo in my eye, and appealed "
    "to the faucet."
)
MAX_CHARS = 160


EXPECTED_CHARS = 151
REQUIRED_ELEMENTS = ("resolution", "shower arguments", "12:17 a.m.",
                     "Jan 1", "won three", "shampoo", "faucet")


def validate(entry: str) -> str:
    """Return the entry unchanged if it passes every gate rule.

    The checks mirror the sealed scorer (UTF-8 text, 1..160 chars,
    not only whitespace) and then go further: one physical line, no
    surrounding quotes or padding, the exact pinned length so an
    accidental edit cannot silently change the judged text, and the
    confession beats present in escalation order with the faucet
    last, where the punchline has to land.
    """
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if entry != entry.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate allows 1..{MAX_CHARS}")
    if len(entry) != EXPECTED_CHARS:
        raise ValueError(f"entry drifted to {len(entry)} chars, pinned at {EXPECTED_CHARS}")
    if any(ch in entry for ch in "\n\r\t"):
        raise ValueError("entry must be a single line without tabs")
    if entry[0] in "\"'" and entry[-1] == entry[0]:
        raise ValueError("entry must not be wrapped in quotes")
    if not entry.endswith("faucet."):
        raise ValueError("entry must land on the faucet as its last word")
    positions = []
    for required in REQUIRED_ELEMENTS:
        index = entry.find(required)
        if index < 0:
            raise ValueError(f"entry is missing required element: {required}")
        positions.append(index)
    if positions != sorted(positions):
        raise ValueError("confession beats must escalate in order")
    entry.encode("utf-8")  # the gate reads UTF-8; fail here, not there
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
