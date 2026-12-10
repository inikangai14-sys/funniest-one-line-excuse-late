"""The Funniest One-Line Excuse for Being Late -- make.fun entry.

Writes exactly one line -- the funniest excuse for being late -- to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt``).

The line is written fresh in this session: a double-beat escalation
("snapped, ... snapped") with a one-phrase callback punch
("walked out on me" -- the shoe literally walks out, and abandons me).
No gloss after the punchline, no universal claim, no leading negation.
"""

import os

ENTRY = "My shoelace snapped, my spare snapped, and my shoe walked out on me."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-120")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be exactly one line")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # no trailing newline: exactly one line
    # Verify the write round-trips byte-identically before exiting.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("entry.txt did not round-trip byte-identically")


if __name__ == "__main__":
    main()
