"""The Smaller Half: a one-line excuse for eating the last cookie.

The joke begins with an act of generosity that immediately collapses
under its own logic. The speaker breaks the last cookie in half to
share it, notices that one half is unavoidably smaller, and decides
that the only way to stop anyone being short-changed is to eat both
halves personally. Nobody gets the smaller half because nobody gets
anything at all, which the speaker presents as perfect fairness
achieved through universal deprivation. The closing "Fair is fair"
is the smug punchline: a phrase normally used to settle a dispute is
deployed here to bless the speaker's own greed as if it were justice.

The angle is deliberately plain and domestic. It avoids blaming
Santa, hiding witnesses or evidence, staging a rescue, performing
quality control, or framing the cookie as therapy, and it contains
no pun. The humour comes from the escalation itself: a fair impulse
followed one step too far, until the act of sharing quietly becomes
an excuse for eating everything while sounding principled about it.

Running this module writes the single entry line to entry.txt in the
configured output directory and prints it to standard output.
"""

import os


ENTRY = (
    "I broke it in half to share, then ate both so nobody "
    "would get the smaller half. Fair is fair."
)


def validate(entry):
    """Check that *entry* satisfies the one-line entry gate.

    The gate requires UTF-8 text of between 1 and 120 characters on a
    single line, with no surrounding whitespace. Returns the entry
    unchanged so callers can use the validated value directly.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= 120, "entry must be 1-120 characters"
    assert "\n" not in entry, "entry must be a single line"
    assert "\r" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    return entry


def output_dir():
    """Return a writable directory for entry.txt, creating it if needed.

    Honours the MAKEFUN_OUTPUT_DIR environment variable and defaults to
    /output. Writability is probed with a temporary probe file; if the
    preferred directory cannot be created or written to, a local
    output/ directory is used instead.
    """
    preferred = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok\n")
        os.remove(probe)
        return preferred
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    """Validate the entry, write it to entry.txt, and print it."""
    entry = validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
