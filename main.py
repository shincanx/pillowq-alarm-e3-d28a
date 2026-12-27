#!/usr/bin/env python3
"""I Did Not Set It -- a pillow files its morning grievance.

The angle here is misdirected blame at the snooze button that is not a
button. Most pillow complaints lean on drool, flipping to the cool side,
or being hugged too hard; this one picks the daily 7 a.m. ritual instead.
The owner hears the alarm, refuses to open their eyes, and treats the
pillow like the snooze control itself, driving their forehead down into
the stuffing as though pressure on feathers could buy nine more minutes.

That physical image does the setup in one motion: slamming a head into
something soft is both violent and pointless, which is exactly the comedy
of a half-asleep person negotiating with furniture. The pillow, who has
absorbed the blow, gets the last word by pointing out the obvious flaw in
the owner's logic -- the pillow never set the alarm in the first place.
The punchline lands on "set it" because the whole sentence has been
building a little courtroom case: an accusation, the evidence of the
head-slam, and then the defence that the accused was innocent all along.

Craft notes for the gate: the sealed scorer accepts UTF-8 text of 1 to
160 characters, so the line is kept to a single tight sentence well under
that cap, with no links, handles, or extra sentences. One sentence also
keeps the joke honest -- a complaint that rambles would lose the snap of
the final clause, and every word before the turn exists only to make the
turn feel earned. The program itself is deliberately boring: standard
library only, it resolves the output directory from MAKEFUN_OUTPUT_DIR
with a fallback to /output, creates that directory if needed, and writes
the exact line plus a trailing newline to entry.txt.
"""

import os

# The exact entry text. Keep it as one sentence: the head-slam is the
# visual gag, and the closing clause is where the pillow turns the blame
# back on the person who actually chose the wake-up time.
ENTRY = (
    "You snooze your alarm by slamming your head into me, "
    "as if I were the one who set it."
)


def main() -> None:
    # Guard the gate locally: if a future tweak ever pushed the line
    # past 160 characters, fail loudly here instead of shipping an
    # entry the sealed scorer would mark invalid without judging it.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside gate"
    # The grader hands us MAKEFUN_OUTPUT_DIR; /output is the documented
    # fallback when the variable is absent during a local run.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write UTF-8 with a single trailing newline so the file is clean
    # text for the 1-to-160-character gate and nothing else sneaks in.
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
