"""One line, at most 199 characters: the restart popup, finally honest.

Technique: focus-steal consent. The popup grabs keyboard focus a beat
before your Enter lands, so the keystroke meant to send an apology
confirms Restart now instead -- and the apology count goes up by one.
133 characters, deterministic, stdlib only, no network. The count is
checked at run time below, so the line can never drift past the gate.
"""

import os

LINE = (
    "Restart required. You pressed Enter to send your second apology "
    "for the delay. We had focus. Draft the third during the progress bar."
)


def main() -> None:
    # Gate: exactly one line, 1..199 characters, never only whitespace.
    if not 1 <= len(LINE) <= 199 or "\n" in LINE or not LINE.strip():
        raise ValueError("line breaks the 199-character one-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
