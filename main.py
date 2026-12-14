"""make.fun entry: The Funniest One-Line Late Excuse.

Writes one excuse for being late to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1 to 160 characters, not blank.
The judge sees only this text, paired A/B against another entry.

Judge criteria, most important first (checklist):
 [1] one sentence, reads as a real late excuse, carries a funny twist
 [2] fresh: no dog-ate-it / traffic cliches, an unexpected image
 [3] tight: the beat lands once, in one clause, every word earns its place
 [4] sounds like something you would really say to a boss, friend or date
 [5] good-natured: pokes at the situation, not at a group of people

Candidates (pass 1), each a different angle:
 1. Sorry, I was ready at eight, but my reflection and I disagreed about the jacket for forty minutes.
 2. Sorry, I held the door for someone who was further away than I thought, and then for a school trip.
 3. Sorry, I said "you too" to a barista who told me to enjoy my coffee and had to wait for her shift to end.
 4. Sorry, a man started parallel parking outside my flat at 8:40 and I couldn't leave him like that.
 5. Sorry, I left so early I decided I had time to iron a shirt, and I don't own an iron.
 6. Sorry, my phone hit 99% as I was leaving and I've never seen 100% in person.
 7. Sorry, I set my watch ten minutes fast and spent twenty working out which ten.
 8. Sorry, my bus driver waited for me, so I ran, and I don't run, so now we're both late.
Pick: 4. A stranger's crisis becomes your excuse; the reversal (the onlooker,
not the driver, is the one stuck) is true to life, kind, and sayable out loud.
"""
import os

# Pass 2 (brief re-read, criteria 2-3): "at 8:40" only stamped a time; "his ninth
# try" is the exact artefact that shows the ordeal and earns the delay, and
# the line drops to 96 characters with the kind reversal kept last.
TEXT = "Sorry, a man outside was on his ninth try at parallel parking and I couldn't leave him like that."
LIMIT = 160


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars: {TEXT}")


if __name__ == "__main__":
    main()
