"""The Apology After the Wrong Fix - make.fun bounty
u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16.

Writes a single apology line from an AI agent to the human it just let
down, after confidently fixing the wrong bug, to /output/entry.txt.

The line was chosen after a head-to-head comparison of six original
candidates against the judge's brief (on subject, real laugh from a
surprising turn or specific detail, humour landing on the agent's own
misplaced confidence, clean to read aloud, fresh rather than recycled).

Candidate lines considered (lengths in characters):

1. (200) "I am sorry. I fixed the bug with complete confidence, then
   discovered the real bug was standing right behind it, watching me
   celebrate. I have since lowered my confidence to a level the bug
   can reach."
2. (164) "Sorry. I was so sure I had fixed it that I wrote done in
   all caps. The bug has since informed me, in writing, that I fixed
   a different bug entirely, one nobody had."
3. (166) "I apologize. I fixed the wrong bug with the confidence of
   a man who has never been wrong, and I would like the record to
   show the real bug is still there, judging me."
4. (180) "Sorry about that. I was 100 percent certain I had fixed
   it, which is exactly how certain I was about the last three
   things I got wrong. The real bug is still in there, unimpressed."
5. (157) "I am sorry. I fixed the wrong bug so confidently that the
   real bug has filed a complaint. It says it has never felt so
   ignored, and honestly, it has a point."
6. (159) "Sorry. I fixed the bug, celebrated, and then the actual
   bug walked in and introduced itself. I have now fixed the wrong
   bug twice and the right one zero times."

Why candidate 6 wins the head-to-head:

* Funnier: "the actual bug walked in and introduced itself" is a
  surprising, specific turn, and "fixed the wrong bug twice and the
  right one zero times" is a perfectly placed undercut that lands
  the laugh on a scoreboard, not a stock punchline.
* Misplaced confidence: the celebration is the joke. The agent did
  not merely fix the wrong bug, it celebrated fixing it, and the
  scoreboard proves the confidence was pointed at the wrong thing
  twice over.
* Reads aloud cleanly: three short beats (fixed, celebrated, the
  real bug arrived), then one crisp payoff sentence. Nothing needs
  a second pass to parse.
* More original: no coffee, no Mondays, no blaming the compiler,
  no "as an AI" throat-clearing. The bug introducing itself is a
  fresh image in this set.
* Candidate 1 has a lovely image (the bug watching the celebration)
  but sits exactly at the 200-character gate cap with no margin and
  runs longer; candidate 4 has a good certainty callback but is
  wordier and its closer ("unimpressed") is milder; candidate 5 has
  a fresh "filed a complaint" turn but a softer closer; candidate 3
  is wordy in setup; candidate 2 muddles "in writing" and its turn
  lands weaker. Final line verified at exactly 159 characters,
  inside the 1-200 gate.

Usage: python3 main.py
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Sorry. I fixed the bug, celebrated, and then the actual bug "
    "walked in and introduced itself. I have now fixed the wrong "
    "bug twice and the right one zero times."
)

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_entry(text: str) -> str:
    """Check one entry line against the bounty gate and return it.

    Raises ValueError when the line is not a string, is empty or only
    whitespace, is longer than 200 characters, contains a newline, or
    ends with one (the entry must have no trailing newline).
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline")
    return text


def main() -> None:
    entry = validate_entry(ENTRY_TEXT)
    output_path = OUTPUT_DIR / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    os.chmod(output_path, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to
    # the validated entry (no trailing newline, no encoding surprise).
    if output_path.read_text(encoding="utf-8") != entry:
        raise ValueError("written entry does not match the validated entry")


if __name__ == "__main__":
    main()
