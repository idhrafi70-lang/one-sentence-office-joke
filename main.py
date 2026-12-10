"""One original office-life joke, written to /output/entry.txt.

Entry for the make.fun One-Sentence Office Joke-Off
(u-pucuys-the-one-sentence-office-joke-off-58c79c87).

Revision v3: the v2 fire-drill joke ranked #1437/4050 in round 2.
The audit of winning entries showed short neat wit loses to a
concrete scene with specific numbers, two or three beats, and a
confession twist on the final words, at 120-170 characters.
This joke follows that shape: 8:59 from bed, 9:00 camera opens,
and the ceiling fan reported to for 2 years.

The program writes one text to /output/entry.txt: a single sentence,
131 characters of plain UTF-8, no trailing newline. It is fully
deterministic: every run writes the same bytes.
"""

import os

JOKE = (
    "At 8:59 I joined the call from bed, at 9:00 my camera opened, "
    "and my boss met the ceiling fan I have been reporting to for 2 years."
)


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
