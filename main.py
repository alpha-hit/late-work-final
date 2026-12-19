"""One line: the funniest excuse for being late to work (final round).

Three original candidates were drafted in this session:

1. CHOSEN: the supply-closet scene below. A mundane, instantly visual
   workplace moment (an office chair rolling its rider somewhere), one
   absurd concrete rule (the door opens only for toner carriers), an exact
   time (8:41) and amount of lateness (23 minutes), and a deadpan
   confession ending on the wrong object in hand: a stapler. Setup and
   punchline are both in the line, it is easy to say to a manager, and it
   sounds ridiculous yet just believable enough to get off the hook.

2. REJECTED: "Sorry I'm late: security stopped me at 8:47 because the
   break-room microwave beeped at my badge, and I couldn't prove I wasn't
   a burrito." Funny image, but the setup has a logic hole (why would the
   microwave beep at a badge?) that the judge has to paper over, and the
   punchline needs more explaining than the chosen line.

3. REJECTED: "Sorry I'm 19 minutes late: our printer chose 8:52 to print
   214 test pages, one every time I looked away, so I had to stare it
   down." Relatable and specific, but printer-misbehaviour is a well-worn
   workplace cliché, so its twist is the least fresh of the three.

The gate wants UTF-8 text of 1 to 140 characters in entry.txt inside the
output directory the grader names with MAKEFUN_OUTPUT_DIR (/output in the
sandbox). The chosen line is 133 characters.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm 23 minutes late: at 8:41 my chair rolled me into the "
    "supply closet, and it only opens for toner carriers — I had a stapler."
)


def main() -> None:
    # Gate guard: one line, 1 to 140 characters, never only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip() == LINE and "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
