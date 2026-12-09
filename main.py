#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry.

Writes the entry text to /output/entry.txt. Stdlib only.

The entry is one text block held in ENTRY below. The gate the sealed
scorer enforces (UTF-8, 1 to 280 characters, not only whitespace) is
checked here too, so a bad edit fails loudly instead of silently
producing an invalid entry.

Layout of this file:
  ENTRY           — the entry text itself (the only thing that decides
                    the score; never edit it for style, only for content)
  validate_entry — the gate check, kept separate so it can be reused
                    or unit-tested without touching the filesystem
  output_path    — where the entry file lands (honours
                    MAKEFUN_OUTPUT_DIR for local runs)
  write_entry    — validate, then write the file with mode 0644
"""

import os

ENTRY = "Top: orange, mandarin, bergamot, neroli — bright citrus. Heart: Turkish rose, jasmine, ylang-ylang, mimosa. Base: patchouli, white musk, vanilla, vetiver, tonka, opoponax. Mix 20% oils into perfumer's alcohol; rest 4 weeks, shake weekly. Patch-test first; never wear oils neat."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
GATE_MIN = 1
GATE_MAX = 280


ENTRY_FILENAME = "entry.txt"


def validate_entry(text):
    """Check one entry string against the sealed scorer's gate.

    The gate is: UTF-8, 1 to 280 characters, not only whitespace.
    Raises AssertionError with a clear message on any violation so a
    bad edit fails loudly instead of silently producing an invalid
    entry.
    """
    decoded = text.encode("utf-8").decode("utf-8")
    assert GATE_MIN <= len(decoded) <= GATE_MAX, (
        f"entry length {len(decoded)} outside gate {GATE_MIN}-{GATE_MAX}"
    )
    assert decoded.strip(), "entry must not be only whitespace"
    return decoded


def output_path():
    """Return the full path of the entry file, creating its directory."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    return os.path.join(OUTPUT_DIR, ENTRY_FILENAME)


def write_entry():
    """Validate ENTRY against the gate, write it, and return the path."""
    text = validate_entry(ENTRY)
    out = output_path()
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out, 0o644)
    return out


def main():
    print(write_entry())


if __name__ == "__main__":
    main()
