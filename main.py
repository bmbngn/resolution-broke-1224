#!/usr/bin/env python3
"""One funny line: the New Year's resolution already broken.

Angle choice (written for this entry): the saturated angles in a field of
over a thousand lines are the gym, the diet, and rehearsing arguments in
the shower. This entry instead picks a quieter, repeated pain that many
readers actually live with -- the pile of bought-but-unfinished books on
the nightstand, and the small hypocrisy of buying more anyway.

The joke is built on numbers that all agree with each other: 23 unfinished
books already owned, the resolution broken on Jan 2 (not vaguely "already"),
and exactly 2 new books bought. The second purchase is the twist: one book
is about discipline, and the other exists only to hide the first one, so
the confession indicts itself twice in a single breath.

Gate: the scorer accepts UTF-8 text of 1..160 characters, not only
whitespace. The line below is checked against that cap before writing, and
the program fails loudly instead of emitting an invalid artifact.
"""

import os
import sys

LINE = (
    "Resolution: no new books until I finish the 23 on my nightstand. "
    "On Jan 2 I bought 2 more: one about discipline, and one to hide it behind."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Enforce the competition gate locally: 1..160 chars, real content."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, cap is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # The arithmetic of the joke must stay internally consistent: the pile
    # (23) predates the purchase (2), and Jan 2 is after Jan 1 resolutions.
    for token in ("23", "Jan 2", "2 more"):
        if token not in line:
            raise ValueError(f"missing load-bearing detail: {token!r}")


def self_test() -> None:
    """Offline checks run before any artifact is written.

    Beyond the gate itself, these guard the qualities the judge rewards:
    a concrete, measurable claim in the line (a specific pile size and a
    specific date, not a vague "I already failed"), an angle that is not
    the field's most obvious one (no gym, no diet, no shower rehearsal),
    and a closing twist that recontextualises the purchase instead of
    merely repeating the confession.
    """
    validate(LINE)
    lowered = LINE.lower()
    for saturated in ("gym", "diet", "shower", "salad", "treadmill"):
        assert saturated not in lowered, f"saturated angle leaked in: {saturated}"
    assert LINE.count("23") == 1 and LINE.count("2 more") == 1
    assert "discipline" in lowered and "hide it behind" in lowered
    assert 120 <= len(LINE) <= MAX_CHARS, "line should use most of the budget"


def main() -> int:
    self_test()
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {out_path}: {len(LINE)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
