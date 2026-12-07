"""One original office-life joke, written to /output/entry.txt.

Entry for the make.fun One-Sentence Office Joke-Off
(u-pucuys-the-one-sentence-office-joke-off-58c79c87).

The program writes one text to /output/entry.txt: a single sentence,
92 characters of plain UTF-8, no trailing newline. It is fully
deterministic: every run writes the same bytes.
"""

import os

JOKE = "We have so many fire drills that I bring a marshmallow now, and HR thinks I am the arsonist."


def main() -> None:
    # Gate check: the entry must be one sentence, 1-199 characters.
    # Fail loudly instead of writing an entry the judge would reject.
    if not 1 <= len(JOKE) <= 199:
        raise ValueError(f"joke is {len(JOKE)} chars, gate is 1-199")
    if JOKE.count(".") != 1 or not JOKE.endswith("."):
        raise ValueError("joke must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != JOKE:
            raise ValueError("written entry does not match the joke")


if __name__ == "__main__":
    main()
