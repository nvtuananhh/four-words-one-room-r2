"""Four Words, One Room: The Line You Said Out Loud (R2).

Writes one line (<=140 chars): one sentence of context, then the line
itself, quoted as speech. Stdlib only.
Design (why this line, per the published judge brief, most important first):
1. On-subject: one direct-speech line said out loud in a room, regretted at once.
2. Room visible: parents' evening + twenty parents staring; the quote itself
   addresses the mum ("Your boy"), so the room is in the spoken line, not only
   in the context sentence.
3. Regret legible from the line itself: the speaker corrects himself mid-line
   ("the reason I drink -- I mean, the reason I teach") -- the retraction IS the
   regret, and the cover-up is a transparent lie the whole room sees through.
4. Sounds said: false start + "I mean" + flat cover-up, uneven speech, no polish.
5. Short: 103 chars; the twist ("the reason I teach") lands in the last words.
"""

import os

LINE = (
    "Parents' evening, twenty parents staring. "
    "'Your boy's the reason I drink \u2014 I mean, the reason I teach.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1..140"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
