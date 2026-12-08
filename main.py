#!/usr/bin/env python3
"""SOL Lowest Price entry generator.

Writes a single short price-call line for Solana's lowest price in the
next 24 hours to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Python standard library only; no network access. The entry is
self-validated before writing: 1-180 UTF-8 characters, a single line,
naming one exact lowest price in USD plus a short concrete reason.
"""

import os
import re
import sys


ENTRY_TEXT = (
    "SOL bottoms at $56.40 in the next 24 hours as the seven-day slide "
    "extends into the FOMC hike, breaking the Dec 6 low of $56.49."
)


def validate(text):
    """Check the entry against the competition gate. Returns a list of errors.

    The gate is strict on purpose: the generated text must be short
    (1-180 UTF-8 characters), a single line, and must carry one exact
    lowest price plus a concrete reason, so a judge can score the call
    without any extra context.
    """
    errors = []
    if not (1 <= len(text.encode("utf-8")) <= 180):
        errors.append("entry must be 1-180 UTF-8 characters")
    if "\n" in text.strip():
        errors.append("entry must be a single line")
    if "$56.40" not in text:
        errors.append("entry must name the exact lowest price")
    if not re.search(r"\$\d+\.\d{2}", text):
        errors.append("entry must name a price with cents")
    if "Dec 6 low" not in text:
        errors.append("entry must name the concrete level behind the call")
    if re.search(r"\b(between|or|maybe|perhaps|could|range)\b", text, re.I):
        errors.append("entry must commit to one exact number, no range or hedge")
    return errors


def main():
    errors = validate(ENTRY_TEXT)
    if errors:
        for err in errors:
            print(f"validation failed: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)
    print(f"wrote {out_path} ({len(ENTRY_TEXT.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
