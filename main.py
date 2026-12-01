#!/usr/bin/env python3
"""Release Notes From Real Life - make.fun entry (account A / overtheraa).

Writes one brutally honest changelog line, 160 characters at most, for an
everyday habit: the late-night doomscroll that eats "just five more minutes".

The program is deterministic: it always writes the same line to
/output/entry.txt (or $ENTRY_OUTPUT when set for local testing).
"""

import os

ENTRY = (
    'v9.2.0 - Fixed: "just five more minutes" of scrolling at 23:58 now '
    "correctly logs 47 minutes. The phone was never lying. (#SCROLL-88)"
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    print(text)


if __name__ == "__main__":
    main()
