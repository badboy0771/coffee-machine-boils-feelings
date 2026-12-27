"""The coffee machine's own excuse for being slow on Monday.

Writes one funny line, in the machine's first-person voice, to
/output/entry.txt. Pure standard library, no input, deterministic.

The joke: the machine is not broken, it is emotionally processing
Friday's decaf over the weekend, and unlike a human it literally
has to boil its feelings (steam, boiler, pour) before it can serve.
Monday is named in the first three words so the excuse can only
belong to a Monday morning, and every verb after that (steaming,
boil, pour) is something a coffee machine actually does.
"""

import os

LINE = (
    "It's Monday, give me a minute: I'm still steaming about "
    "Friday's decaf, and unlike you, I have to boil my feelings "
    "before I can pour."
)

# The harness reads exactly this path; nothing else is printed
# into the entry, so the judge sees only the excuse itself.
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def validate(line):
    """Gate check: UTF-8 text of 1..160 characters, one line."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"line is {len(line)} chars, gate is 1..160")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")  # raises if not encodable
    return line


def main():
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write straight to the destination (no tempfile: the grader
    # runs as another user) and make it world-readable.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")
    print(line)


if __name__ == "__main__":
    main()
