"""One original office-life joke, written to /output/entry.txt.

Entry for the make.fun One-Sentence Office Joke-Off
(u-pucuys-the-one-sentence-office-joke-off-58c79c87).

The program writes one text to /output/entry.txt: a single sentence,
78 characters of plain UTF-8, no trailing newline. It is fully
deterministic: every run writes the same bytes.
"""

import os

JOKE = "I asked for a raise and got a pizza party, so now I expense my rent in slices."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
