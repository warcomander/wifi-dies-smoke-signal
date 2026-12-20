"""Backup plan, one sentence, written to the grader output file.

Premise: the Wi-Fi dies completely, so the narrator runs the 9 a.m.
meeting by smoke signal, opens with the corporate passive-aggressive
classic transplanted onto the absurd medium -- "per my last smoke
signal" -- and adjourns when the blanket catches fire. Three beats,
each doing comedic work: the ritual, the quotable phrase, and the
physical-comedy button. It reads cleanly aloud and repeats easily.
"""

import os

# The entry text itself: a single sentence, well inside the 1-240
# character gate, with no link, account name, personal detail or
# file reference anywhere in it.
ENTRY_TEXT = (
    'When the Wi-Fi dies, I run my 9 a.m. meeting by smoke signal, '
    'open with "per my last smoke signal," and adjourn when the '
    'blanket catches fire.'
)

DESTINATION = "/output/entry.txt"
SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 240


def validate(text):
    """Check the text against every stated limit before writing."""
    length = len(text)
    if length < SHORTEST_ALLOWED or length > LONGEST_ALLOWED:
        raise ValueError("length outside the 1-240 gate: %d" % length)
    if text != text.strip():
        raise ValueError("leading or trailing whitespace is not allowed")
    if "\n" in text or "\r" in text:
        raise ValueError("the entry must be exactly one line")
    if "  " in text:
        raise ValueError("single spaces only, so it reads cleanly aloud")
    if not text.endswith("."):
        raise ValueError("the entry must end with a full stop")
    lowered = text.lower()
    for banned in ("http", "www.", "@"):
        if banned in lowered:
            raise ValueError("no links or account names: %s" % banned)
    return text


def emit(text, destination=DESTINATION):
    """Validate, create the output folder, and write UTF-8 text."""
    checked = validate(text)
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(checked)
    return checked


if __name__ == "__main__":
    emit(ENTRY_TEXT)
