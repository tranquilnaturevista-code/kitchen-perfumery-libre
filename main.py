#!/usr/bin/env python3
"""Write one short Libre-inspired DIY perfume recipe to /output/entry.txt.

Original inspired-by blend from the public notes only: lavender,
mandarin, blackcurrant and petitgrain on top; lavender, orange
blossom and jasmine in the heart; musk, vanilla, cedar and ambergris
in the base. One 30.0 g bottle at 20% oils (6.0 g note oils/accords
plus 24.0 g perfumer's ethanol), every ingredient in grams a beginner
can weigh on a 0.1 g kitchen scale, short mixing and maceration
steps, and one patch-test safety note.
"""

import os
import sys

ENTRY = (
    "Libre-inspired kitchen perfume (original, one 30 g bottle). "
    "Needs oils/accords, perfumer's ethanol, glass bottle, 0.1 g scale.\n"
    "Top: lavender 0.6 g, mandarin 0.6 g, blackcurrant 0.3 g, "
    "petitgrain 0.3 g. Heart: lavender 0.8 g, orange blossom 0.8 g, "
    "jasmine 0.6 g. Base: musk 0.8 g, vanilla 0.6 g, cedar 0.4 g, "
    "ambergris accord 0.2 g. Perfumer's ethanol 24.0 g. "
    "Total 30.0 g (20% oils).\n"
    "1) Tare bottle on scale; add base, heart, then top, checking "
    "weights. 2) Add ethanol, cap, label date, roll 1 minute until clear. "
    "3) Macerate 14 days cool/dark; swirl daily week 1, paper-test "
    "days 7 and 14, wait 7 more if sharp. Lavender-citrus, white "
    "flowers, warm vanilla-musk drydown.\n"
    "Patch-test 1 drop on inner elbow; wait 24 hours before wearing, "
    "stop if itchy or red."
)


def validate_entry(entry: str) -> None:
    """Raise SystemExit unless *entry* satisfies the bounty gate."""
    if not entry.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(entry) <= 800:
        print(
            f"gate failure: entry is {len(entry)} characters, "
            "must be 1-800",
            file=sys.stderr,
        )
        sys.exit(1)
    if entry != entry.strip():
        print(
            "gate failure: entry has leading/trailing space",
            file=sys.stderr,
        )
        sys.exit(1)
    entry.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        print("gate failure: entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    print(f"Wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
