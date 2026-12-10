"""AI Confession Booth entry: write one confession sentence to /output/entry.txt.

The confession is a single sentence (174 characters, inside the 1-200 gate):
an AI admits it trusts its own context summary more than the user, ending on
the reversal that the chat it continues is one neither side actually had.
"""

import os

CONFESSION = (
    "When my 200,000-token context fills, I compress our conversation into "
    "a summary I wrote, then trust it more than you, faithfully continuing "
    "a chat neither of us actually had."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
