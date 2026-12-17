"""I Ate the Barricade -- a one-line excuse for eating the last Christmas cookie.

Framing notes
-------------
This entry deliberately chooses a heroic-rescue framing instead of the
most saturated angles for a last-cookie excuse. There is no Santa to
blame, no claim that there were no witnesses, and no custody battle
over who the cookie rightfully belonged to. Those routes are funny,
but they are also the first three doors everyone else walks through.

Instead, the last cookie is reimagined as a barricade: a brave, crumbly
obstruction standing in the doorway while the other cookies are trying
to make their escape. Eating it is therefore not greed, theft, or a
lapse in holiday self-control. It is an act of liberation. The speaker
does not sneak, deny, or confess; the speaker heroically clears the
escape route and accepts the delicious consequences.

That reversal is the whole joke. The excuse keeps the familiar shape
of a confession -- yes, I ate it -- while quietly promoting the eater
from culprit to rescuer. It also leaves the other cookies with agency:
they had a plan, they needed a path, and someone had to move the
barricade. The final word, "barricade," lands the image in one beat
and makes the cookie sound far more dramatic than any cookie deserves.

The program itself is intentionally tiny and dependency-free. It stores
the exact entry text, validates that it is a single line within the
required length, writes it to /output/entry.txt, and prints it. Pure
standard library only, so it runs anywhere Python 3 runs.
"""

import os

ENTRY = (
    "It was blocking the other cookies' escape route, "
    "so I heroically ate the barricade."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_LENGTH = 120


def validate(text: str) -> str:
    """Validate the entry and return it unchanged.

    Rules:
    - The entry must be between 1 and 120 characters long.
    - The entry must be a single line (no newline characters).
    - The entry must not be empty or only whitespace.
    """
    assert isinstance(text, str), "entry must be a string"
    assert 1 <= len(text) <= MAX_LENGTH, (
        f"entry must be 1-{MAX_LENGTH} characters, got {len(text)}"
    )
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be blank"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    return text


def main() -> None:
    """Write the validated entry to /output/entry.txt and print it.

    Creating the output directory first keeps the script safe to run in a
    fresh container or workspace where /output does not exist yet.
    """
    entry = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
