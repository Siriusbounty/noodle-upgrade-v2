#!/usr/bin/env python3
"""One Packet, One Genius Upgrade -- entry program (v2).

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

The upgrade: stir a spoon of peanut butter and chili crisp into the
broth OFF the heat until it turns silky and brick-red. The residual
heat melts the peanut butter into a satay-stall emulsion without
splitting it or dulling the chili crisp -- nutty, glossy, brick-red.

Stdlib only, deterministic, no network. Same bytes on every run.
"""

import os
from pathlib import Path

ENTRY = (
    "Stir a spoon of peanut butter and chili crisp into the broth off "
    "the heat until it turns silky and brick-red; the bowl smells like "
    "a satay stall."
)

MAX_CHARS = 180  # kit gate: /output/entry.txt must be 1-180 characters


def main() -> None:
    text = ENTRY
    assert text, "entry must not be empty"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
    )
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert all(ord(ch) < 128 for ch in text), "entry must be ASCII"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    # Read-back verification: the file must hold the entry byte for byte.
    back = out.read_text(encoding="utf-8")
    assert back == text, "read-back mismatch: entry.txt differs from ENTRY"
    assert len(back) == len(text) and 1 <= len(back) <= MAX_CHARS, (
        "read-back failed the kit gate"
    )


if __name__ == "__main__":
    main()
