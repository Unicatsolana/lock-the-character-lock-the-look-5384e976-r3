# Test results — lock-the-character-lock-the-look-5384e976-r3

Run 2026-12-15 (WIB), python3, stdlib only.

- `python3 main.py /tmp/lc3/out/entry.txt` — exit 0, entry.txt written.
- Char count: 1000 exactly (`wc -c` = 1000, `len(text)` = 1000),
  inside the 1-1000 assert in main.py.
- Second run to a different temp dir: byte-identical output
  (`diff` clean) — deterministic.
- sha256 of entry.txt:
  7ab27868223fb07eaefa3f0615a47d48e7dfa070f5004eb619d7b749f267934f
- Interface matches entry 2 exactly: argv[1] is the output file path,
  default `/output/entry.txt`; parent dir auto-created.
- LICENSE byte-identical to entry 2 (MIT).

Entry text verbatim:

```
Copy these 3 cards; swap name/colors.
CARD 1 CHARACTER, paste word for word: Nia, round face, green eyes, copper bob, 3 freckles left cheek, yellow coat #F2C230, blue boots #2456A6, red backpack, head 1/4 height, flat 2D cartoon. Sheet: front/3-4/side/back, 6 expressions, 5 poses, mouths A-E-I-O-U-rest. Attach at 0.8 (no LoRA needed), or LoRA 25 crops. Seed: 1000 + shot number.
CARD 2 SHOT: [Card 1], [action+face], [place], [size+move], [light]. E.g. laughing over a puddle, dawn market, medium tracking, soft light. Avoid: new face/hair/outfit, extra fingers, text, flicker. Still first; animate 3-5s; open wide 2s; prior last frame starts next; cut mid-action; keep direction/eyeline.
CARD 3 SOUND/EXPORT: one cloned voice, slight lisp, same settings, max 12 words/shot, 0.3s pauses, match mouths. Voice -14 LUFS, music -22 ducked 6dB, ambience -28, effects on contact. Freeze vs sheet; fail: seed+1 or reference+0.1, one change only. Deflicker, 12>24fps, 2x upscale last, 1080p CRF16 AAC 320k.
```
