#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry.

Writes the entry text to /output/entry.txt. Stdlib only.

The entry is one text block held in ENTRY below. The gate the sealed
scorer enforces (UTF-8, 1 to 280 characters, not only whitespace) is
checked here too, so a bad edit fails loudly instead of silently
producing an invalid entry.
"""

import os

ENTRY = "Top: orange, mandarin, bergamot, neroli — bright citrus. Heart: Turkish rose, jasmine, ylang-ylang, mimosa. Base: patchouli, white musk, vanilla, vetiver, tonka, opoponax. Mix 20% oils into perfumer's alcohol; rest 4 weeks, shake weekly. Patch-test first; never wear oils neat."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
GATE_MIN = 1
GATE_MAX = 280


def write_entry():
    """Validate ENTRY against the gate, write it, and return the path."""
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert GATE_MIN <= len(text) <= GATE_MAX, f"entry length {len(text)} outside gate 1-{GATE_MAX}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out, 0o644)
    return out


def main():
    print(write_entry())


if __name__ == "__main__":
    main()
