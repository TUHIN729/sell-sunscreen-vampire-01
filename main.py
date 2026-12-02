"""Sell Sunscreen to a Vampire — make.fun entry (program/v1).

Writes exactly one line to /output/entry.txt: the pitch that sells
sunscreen to a vampire.

The line reframes the vampire's real loss: not the burn, but the dawn
itself. Four hundred years without a sunrise — one bottle of SPF 100
buys the morning back. Sunscreen and vampire are both unmistakable,
the twist is the sunrise the vampire has never seen, and the close
("Buy the morning back") is the sale. Tightened on revision:
"You've" for "You have" — punchier, one breath, same close.
"""

import os

ENTRY = (
    "You've waited 400 years to see a sunrise \u2014 one bottle of "
    "SPF 100 and dawn is yours, Count. Buy the morning back."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of /output; never remove the directory
    # itself (the grader mounts it root-owned).
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
        elif os.path.isdir(path):
            import shutil

            shutil.rmtree(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
