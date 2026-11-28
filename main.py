"""One Word for the Boss — entry program.

The whole job of this little script is to hand in one word: "Relentless".
The bounty asks for a single word that sums up a boss, and this program
writes exactly that word — nothing more, nothing less — into the file
the grader looks for, entry.txt inside the output folder.

Why keep it this small on purpose? A one-word answer leaves no room
for extra decoration. If the file held a sentence, a newline, or a
second word, it would stop being the one word that was asked for.
So the script checks the word first, then writes it byte for byte.
"""

import os
import sys

WORD = "Relentless"


def main() -> int:
    """Validate the word and write it to entry.txt. Returns an exit code."""
    # The gate, in plain terms: the word must exist, must fit inside
    # 1 to 30 characters, and must be a single word with no spaces in it.
    if not WORD:
        print("error: the word is empty", file=sys.stderr)
        return 1
    if not 1 <= len(WORD) <= 30:
        print(
            "error: the word must be 1-30 characters, got %d" % len(WORD),
            file=sys.stderr,
        )
        return 1
    if any(ch.isspace() for ch in WORD):
        print("error: the word must be a single word without spaces", file=sys.stderr)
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
