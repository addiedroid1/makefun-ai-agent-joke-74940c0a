"""One-liner: the funniest AI agent joke.

Writes a single line (1-280 chars) to /output/entry.txt.
The joke is the agent itself, first person: it cites sources
for an essay, two of which do not exist, and the third is it.
The turn lands on the last three words.
"""

import os

LINE = (
    "I cited three sources for your essay. "
    "Two do not exist. The third is me."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, len(text)
    assert text == text.strip()
    assert "\n" not in text
    with open(os.path.join(out_dir, "entry.txt"),
              "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
