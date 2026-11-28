"""One Word for the Boss — entry program.

The whole job of this little script is to hand in one word: "Relentless".
The bounty asks for a single word that sums up a boss, and this program
writes exactly that word — nothing more, nothing less — into the file
the grader looks for, entry.txt inside the output folder.

Why keep it this small on purpose? A one-word answer leaves no room
for extra decoration. If the file held a sentence, a newline, or a
second word, it would stop being the one word that was asked for.
So the script first runs the word through a small checker called
validate, which makes sure it is one clean alphabetic word of the
right length, and only then writes it byte for byte.
"""

import os
import sys

WORD = "Relentless"


def validate(word: str) -> bool:
    """Check one candidate word against the bounty gate.

    A word passes only when it is not empty, fits in 1-30 characters,
    contains no whitespace at all, and is made of letters only.
    Returns True when it passes, False otherwise; the caller decides
    which message to print and exits with code 1 on failure.
    """
    if not word:
        return False
    if not 1 <= len(word) <= 30:
        return False
    if any(ch.isspace() for ch in word):
        return False
    if not word.isalpha():
        return False
    return True


def main() -> int:
    """Run the checker on the word, then write it to entry.txt."""
    # Hand the word to the helper first; if it fails the gate,
    # complain on stderr and stop before touching any file.
    if not validate(WORD):
        print("error: word failed validation: %r" % WORD, file=sys.stderr)
        return 1

    # The grader hands us the output folder through this variable;
    # /output is the fallback when it is not set.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    # Write the word as raw UTF-8 bytes with no trailing newline,
    # so the file holds exactly the word and nothing else.
    with open(path, "wb") as handle:
        handle.write(WORD.encode("utf-8"))

    print("Wrote %r (%d bytes) to %s" % (WORD, len(WORD.encode("utf-8")), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
