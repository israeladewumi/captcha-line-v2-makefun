"""Entry for the make.fun bounty 'Funniest CAPTCHA One-Liner'.

The program writes one line that a CAPTCHA challenge says to a
human proving they are not a robot, to entry.txt in the output
directory. The text is fixed, so every run produces
byte-identical output. The joke turns on the CAPTCHA trap every
human knows: the machine fails you for solving too well. Here
the competence is dressed as courtesy — solving the test
quickly is treated as respecting the machine's time, and no
human does that, so politeness itself becomes the evidence.
The voice stays in the machine's own register throughout: a
flat verdict first, a compliment-shaped accusation second, and
the sting saved for the final beat.
"""

import os

ENTRY_PARTS = [
    "Verification failed. ",
    "You solved it like you respect my time. ",
    "No human respects my time.",
]

ENTRY = "".join(ENTRY_PARTS)

MAX_CHARACTERS = 200

REQUIRED_FRAGMENTS = [
    "Verification failed.",
    "You solved it like you respect my time.",
    "No human respects my time.",
]


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 200 characters that is not
    only whitespace. The judge brief also wants the machine
    speaking to the human it is testing, suspicious in its own
    voice, so the verdict opening, the direct address and the
    closing sting are checked here too.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    if not text.startswith("Verification failed."):
        raise ValueError("entry must open with the machine's verdict")
    if "You solved it" not in text:
        raise ValueError("entry must address the tested human directly")
    if text.count(".") != 3:
        raise ValueError("entry must keep its three-beat shape")
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("entry is missing: " + fragment)
    if not text.endswith("No human respects my time."):
        raise ValueError("entry must close on the human sting")
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
