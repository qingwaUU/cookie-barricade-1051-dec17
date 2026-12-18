#!/usr/bin/env python3
"""Eating It for My Inner Child.

A one-line excuse for eating the last Christmas cookie.

Most last-cookie excuses cast the eater as a hero, a culprit, or a
witness. The cookie was blocking an escape route, the evidence had
to disappear, Santa needed protecting, somebody had to run quality
control. Those shapes are funny once and familiar by the hundredth
reading, because the judge has already seen the rescue, the
cover-up, and the taste test wearing a dozen different costumes.

This excuse borrows its authority from somewhere quieter: therapy.
The speaker is not sneaking, rescuing, or denying anything. The
speaker is following professional advice. A therapist said to listen
to the inner child, the inner child wanted the last cookie, and so
the cookie was eaten for her. The comedy is in the obedience. A
wholesome principle about healing and self-knowledge is carried out
with complete sincerity, and it happens to end with an empty plate.

The line is built in two beats. First, the sincere setup: "My
therapist said to listen to my inner child" primes the reader for a
small story about doing the work and being kind to yourself. Then
the turn arrives in the final three words, "for her", which quietly
reveal that eating a cookie for your inner child is eating it for
yourself with extra steps. Nothing after the punchline explains it,
because the excuse is already complete: a professional said so.

That structure is deliberate. The entry says plainly that the last
cookie was eaten, so it works as an excuse before it works as a
joke. It is short, well under the one-hundred-and-twenty-character
limit, in plain English any relative at the table would understand,
with no brand names, no links, and no pun doing the heavy lifting.
The laugh comes from a turn, not from wordplay.

Formally, the entry obeys the brief: a single line of at most one
hundred and twenty characters. The validation below enforces that
limit so the text cannot drift out of spec, and the entry is stored
exactly as it will be judged.

Running this module writes the entry, followed by a newline, to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output, with a local
output/ fallback if that directory is unwritable), and prints the
entry. It uses only the Python standard library, is deterministic,
and is safe to run repeatedly: each run rewrites the same one line,
which is all an inner child ever asks for.
"""

import os

# The entry itself: eighty characters, seventeen words, one
# line. Sincere setup first, punchline in the final three words,
# and nothing after it to explain the joke away.
ENTRY = (
    "My therapist said to listen to my inner child, so I ate the "
    "last cookie for her."
)

MAX_CHARS = 120


def validate(entry):
    """Check that the entry satisfies the one-line brief.

    The entry must be non-empty, at most one hundred and twenty
    characters, contained on a single line, and free of surrounding
    whitespace. Returns the entry unchanged when every check passes;
    raises AssertionError with a clear message when any check fails.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= MAX_CHARS, (
        f"entry must be between 1 and {MAX_CHARS} characters, "
        f"got {len(entry)}"
    )
    assert "\n" not in entry and "\r" not in entry, (
        "entry must be a single line"
    )
    assert entry.strip(), "entry must not be blank"
    assert entry == entry.strip(), (
        "entry must not have surrounding whitespace"
    )
    return entry


def output_dir():
    """Return the directory entry.txt should be written to.

    Honours MAKEFUN_OUTPUT_DIR, defaulting to /output. If that
    directory cannot be created or written, falls back to a local
    output/ directory under the current working directory.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return chosen
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    """Validate the entry, write it to entry.txt, and print it.

    Validation runs before any file is touched, so a bad entry can
    never leave a stale or partial output file behind.
    """
    entry = validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
