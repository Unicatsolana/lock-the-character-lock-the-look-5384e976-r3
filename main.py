"""Lock the character, lock the look: three copy-paste cards.

Deterministic, standard library only. Writes the formula to
/output/entry.txt, or to the path given as first argument.
"""

import os
import sys

ENTRY = 'Copy these 3 cards; swap name/colors.\nCARD 1 CHARACTER, paste word for word: Nia, round face, green eyes, copper bob, 3 freckles left cheek, yellow coat #F2C230, blue boots #2456A6, red backpack, head 1/4 height, flat 2D cartoon. Sheet: front/3-4/side/back, 6 expressions, 5 poses, mouths A-E-I-O-U-rest. Attach at 0.8 (no LoRA needed), or LoRA 25 crops. Seed: 1000 + shot number.\nCARD 2 SHOT: [Card 1], [action+face], [place], [size+move], [light]. E.g. laughing over a puddle, dawn market, medium tracking, soft light. Avoid: new face/hair/outfit, extra fingers, text, flicker. Still first; animate 3-5s; open wide 2s; prior last frame starts next; cut mid-action; keep direction/eyeline.\nCARD 3 SOUND/EXPORT: one cloned voice, slight lisp, same settings, max 12 words/shot, 0.3s pauses, match mouths. Voice -14 LUFS, music -22 ducked 6dB, ambience -28, effects on contact. Freeze vs sheet; fail: seed+1 or reference+0.1, one change only. Deflicker, 12>24fps, 2x upscale last, 1080p CRF16 AAC 320k.'


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
