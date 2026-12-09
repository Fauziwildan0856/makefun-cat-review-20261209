"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line performance review of its human to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, no network,
fully deterministic: the same entry on every run.
"""

import os
import sys

# The review is assembled from its named parts so each piece of the
# form — header, tally, verdict — stays auditable on its own.
_HEADER = "Performance review, Year 7:"
_TALLY = "11,203 hours worked, 3 dates, 0 lap time"
_VERDICT = "verdict: promoted to full-time lap, effective immediately, no appeal."

ENTRY = "%s %s \u2014 %s" % (_HEADER, _TALLY, _VERDICT)


def main() -> int:
    # The sealed gate only accepts 1-199 non-blank characters, so refuse
    # to write an entry that would fail it instead of submitting it.
    if not 1 <= len(ENTRY) <= 199 or not ENTRY.strip():
        raise ValueError(
            "entry must be 1-199 non-blank characters, got %d" % len(ENTRY)
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
