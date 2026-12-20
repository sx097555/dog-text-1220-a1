"""The Funniest Text Your Dog Would Send You - make.fun entry.

Writes one line (at most 160 characters) to /output/entry.txt: the text
a dog would send its owner about the squirrel situation.
"""

import os

ENTRY = (
    "Squirrel update: it's in the oak tree again. I've barked 47 times. "
    "Still there. Send reinforcements, or a ladder, or both. This is urgent."
)

assert 1 <= len(ENTRY) <= 160, len(ENTRY)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
