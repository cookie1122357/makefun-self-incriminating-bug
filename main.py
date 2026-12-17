"""Self-Incriminating Bug Lines entry.

Final bug-report subject: underwater launch, Bluetooth off, screen
locked, and the reporter's late discovery about waterproofing.
"""

import os

LINE = (
    "BUG: App crashes when launched underwater with Bluetooth off and "
    "screen locked. Update: my phone isn't waterproof."
)

LIMIT = 200


def check(line):
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, over {LIMIT}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
