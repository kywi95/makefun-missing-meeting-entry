"""Entry for make.fun bounty: The Funniest Excuse for Missing a Meeting.

Brief: One English sentence, 20 words at most: the funniest excuse you
could actually say to your boss after forgetting an important meeting.
Gate: /output/entry.txt, UTF-8, 1-150 characters.
"""

import os

# Polished: dropped the common alarm trope for a fresher, visual
# punchline that still sounds like something you could say to a boss.
EXCUSE = (
    "Sorry, I practiced my update in the mirror, got a standing "
    "ovation from myself, and thought we'd finished."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 150, f"length {len(text)} out of 1-150"
    assert len(text.split()) <= 20, f"{len(text.split())} words, max 20"
    assert "\n" not in text, "must be one line"
    assert text[-1] in ".!?", "must end as a sentence"
    assert sum(text.count(c) for c in ".!?") == 1, "must be one sentence"
    assert "  " not in text, "no double spaces"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
