# Lock the Character, Lock the Look — entry 3, 8 kandidat

Bounty u-jackxyz72-lock-the-character-lock-the-look-5384e976, tutup
2026-12-15T12:00Z, paid 1 dari ~18.320, blind pairwise, cutoff winrate
~0.9999. Batas 1.000 char. Urutan judge: konsistensi karakter, sound +
lip-sync, kualitas visual, reusability, clarity — untuk kreator pemula.

Entry 2 = pipeline 6 langkah padat singkatan (1.000 char): hex palette,
mouth sheet, contoh shot, fallback no-LoRA. Hipotesis entry 3: sup
singkatan padat kalah pairwise di clarity/keramahan pemula; formula
bahasa plain siap copy-paste, satu karakter konkret, angka persis,
menang. Delapan kandidat di bawah semua sudut plain-language berbeda,
semua <=1.000 char, dinilai lawan urutan judge dengan bobot
konsistensi 35, sound/lip-sync 25, visual 15, reusability 15,
clarity 10 (skor /10 per sumbu, total /100).

## A — plain copy-paste recipe (hypothesis, numbered) (1000 char)

```
Copy; swap name/colors.
1 Sheet: Nia, round face, green eyes, copper bob, 3 freckles left cheek, yellow coat #F2C230, blue boots #2456A6, head 1/4 height. Front/3-4/side/back, 6 expressions, mouths A-E-I-O-U-rest.
2 Paste it word for word every prompt. Attach sheet at 0.8 (no LoRA needed) or train LoRA on 25 crops. Seed: 1000 + shot number.
3 Prompt: [description], [action+face], [place], [size+move], [light], flat 2D. E.g. laughing over a puddle, dawn market, medium tracking, soft light. Avoid: new face/hair/outfit, extra fingers, text, flicker. Still first; animate 3-5s.
4 Outfit/props/colors fixed. Open wide 2s; start from prior last frame; cut mid-action; keep direction.
5 One cloned voice, slight lisp, same settings. Max 12 words/shot, 0.3s pauses, match mouths. Voice -14 LUFS, music -22 ducked 6dB, effects on contact.
6 Freeze vs sheet: face/freckles/coat/boots/proportions. Fail: seed+1 or reference+0.1, one change only. Deflicker, 12>24fps, 2x upscale last, 1080p CRF16 AAC 320k.
```

## B — fill-in-the-blank worksheet (977 char)

```
Fill the blanks once; reuse forever.
MY CHARACTER (paste word for word): [name], [face], [eyes], [hair], [mark, one side], [top + hex], [shoes + hex], head 1/4 height, flat 2D.
SHEET: front/3-4/side/back, 6 expressions, 5 poses, mouths A-E-I-O-U-rest. Attach at 0.8, or train LoRA on 25 crops. Seed: 1000 + shot number.
SHOT: [MY CHARACTER], [action+face], [place], [size+move], [light]. Avoid: new face/hair/outfit, extra fingers, text, flicker. E.g. laughing over a puddle, dawn market, medium tracking, soft light. Still first; animate 3-5s.
CONTINUITY: outfit/props/colors fixed; open wide 2s; prior last frame starts next shot; cut mid-action; keep direction.
VOICE: one clone, same settings, max 12 words/shot, 0.3s pauses, match mouths. Voice -14 LUFS, music -22 ducked 6dB, ambience -28, effects on contact.
CHECK: freeze vs sheet: face/mark/outfit/proportions. Fail: seed+1 or reference+0.1, one change only. Deflicker, 12>24fps, 2x upscale last, 1080p CRF16 AAC 320k.
```

## C — 5 things never changed (984 char)

```
Same character every shot = 5 things never changed.
1 WORDS: Nia, round face, green eyes, copper bob, 3 freckles left cheek, yellow coat #F2C230, blue boots #2456A6, head 1/4 height. Paste word for word; never reword.
2 SHEET: front/3-4/side/back, 6 expressions, mouths A-E-I-O-U-rest, attached at 0.8 (or LoRA, 25 crops).
3 SEEDS: 1000 + shot number, always.
4 LOOK: outfit/props/colors and screen direction fixed.
5 VOICE: one clone, slight lisp, same settings, max 12 words/shot.
Change only action, face, place, camera, light, in that prompt order, plus flat 2D. Avoid: new face/hair/outfit, extra fingers, text, flicker. Still first; animate 3-5s. Open wide 2s; prior last frame starts next shot; cut mid-action.
Sound: 0.3s pauses, match mouths, voice -14 LUFS, music -22 ducked 6dB, effects on contact.
Reject any freeze failing face/freckles/coat/boots/proportions vs sheet. Seed+1 or reference+0.1, one change only. Deflicker, 12>24fps, 2x upscale last, 1080p CRF16 AAC 320k.
```

## D — first 60-second short, shot list (970 char)

```
Your first 60-second short, shot by shot.
Nia: round face, green eyes, copper bob, 3 freckles left cheek, yellow coat #F2C230, blue boots #2456A6, head 1/4 height. Sheet first: front/3-4/side/back, 6 expressions, mouths A-E-I-O-U-rest.
Six shots: 1 wide, rain starts. 2 medium, grabs coat. 3 tracking, leaps puddles. 4 close-up, laughs. 5 medium, rescues cat. 6 wide, rainbow, home.
Every prompt: paste her description word for word, then [action+face], [place], [size+move], [light], flat 2D. Attach sheet at 0.8 or LoRA from 25 crops. Seed: 1000 + shot number. Avoid: new face/hair/outfit, extra fingers, text, flicker.
Outfit/colors fixed; prior last frame starts next shot; cut mid-action; keep direction.
One cloned voice, same settings, one line/shot, max 12 words, 0.3s pauses, match mouths. Voice -14 LUFS, music -22 ducked 6dB, splashes on contact.
Freeze vs sheet; seed+1 if face/freckles/coat drift. Deflicker, 12>24fps, 2x upscale last, 1080p CRF16 AAC 320k.
```

## E — block 5 drifts (diagnostic) (990 char)

```
Block 5 drifts.
1 FACE drifts when reworded. Paste word for word: Nia, round face, green eyes, copper bob, 3 freckles left cheek, yellow coat #F2C230, blue boots #2456A6, head 1/4 height. Sheet front/side/back, 6 expressions, at 0.8, or LoRA 25 crops. Seed: 1000 + shot number.
2 OUTFIT drifts when colors are vague. Hex above; outfit fixed. Avoid: new face/hair/outfit, extra fingers, text, flicker.
3 SHOTS jump when each starts fresh. Open wide 2s; last frame starts next; cut mid-action; keep direction. Prompt: [description], [action+face], [place], [size+move], [light], flat 2D. Still first; animate 3-5s.
4 VOICE drifts when settings change. One clone, same settings, max 12 words/shot, 0.3s pauses, match mouths A-E-I-O-U-rest. Voice -14 LUFS, music -22 ducked 6dB, effects on contact.
5 QUALITY drifts on first takes. Freeze vs sheet: face/freckles/coat/boots/proportions. Fail: seed+1 or reference+0.1, one change only. Deflicker, 12>24fps, 2x upscale last, 1080p CRF16 AAC 320k.
```

## F — 3 cards beside you (pre-iteration) (967 char)

```
Keep 3 cards beside you; nothing else changes.
CARD 1 CHARACTER, paste word for word: Nia, round face, green eyes, copper bob, 3 freckles left cheek, yellow coat #F2C230, blue boots #2456A6, red backpack, head 1/4 height, flat 2D. Sheet: front/3-4/side/back, 6 expressions, 5 poses, mouths A-E-I-O-U-rest. Attach at 0.8, or LoRA 25 crops. Seed: 1000 + shot number.
CARD 2 SHOT: [Card 1], [action+face], [place], [size+move], [light]. E.g. laughing over a puddle, dawn market, medium tracking, soft light. Avoid: new face/hair/outfit, extra fingers, text, flicker. Still first; animate 3-5s; open wide 2s; prior last frame starts next; cut mid-action; keep direction/eyeline.
CARD 3 SOUND/EXPORT: one cloned voice, slight lisp, same settings, max 12 words/shot, 0.3s pauses, match mouths. Voice -14 LUFS, music -22 ducked 6dB, ambience -28, effects on contact. Freeze vs sheet; fail: seed+1 or reference+0.1. Deflicker, 12>24fps, 2x upscale last, 1080p CRF16 AAC 320k.
```

## G — director / continuity shoot (979 char)

```
Continuity is the lock.
CAST: Nia, round face, green eyes, copper bob, 3 freckles left cheek, yellow coat #F2C230, blue boots #2456A6, head 1/4 height. Sheet front/3-4/side/back, 6 expressions, mouths A-E-I-O-U-rest, attached at 0.8 or LoRA from 25 crops. Paste description word for word. Seed: 1000 + shot number.
EVERY SHOT: [description], [action+face], [place], [size+move], [light], flat 2D. Avoid: new face/hair/outfit, extra fingers, text, flicker. Approve still; animate 3-5s.
CONTINUITY: outfit/props/colors locked; open wide 2s; prior last frame references next shot; cut on movement; never flip direction; reuse background plate.
VOICE: never recast. One clone, slight lisp, same settings, max 12 words/shot, 0.3s pauses, match mouths. Voice -14 LUFS, music -22 ducked 6dB, effects on contact.
DAILIES: freeze vs sheet: face/freckles/coat/boots/proportions. Reshoot: seed+1 or reference+0.1, one change only. Deflicker, 12>24fps, 2x upscale last, 1080p CRF16 AAC 320k.
```

## H — no-LoRA beginner path (929 char)

```
No LoRA? This still locks the look.
1 Sheet: Nia, round face, green eyes, copper bob, 3 freckles left cheek, yellow coat #F2C230, blue boots #2456A6, head 1/4 height. Front/3-4/side/back, 6 expressions, mouths A-E-I-O-U-rest.
2 Attach sheet every shot at 0.8 if offered. Paste description word for word. Seed: 1000 + shot number. Budget extra re-rolls: the no-LoRA price.
3 Prompt: [description], [action+face], [place], [size+move], [light], flat 2D. Avoid: new face/hair/outfit, extra fingers, text, flicker. Still first; animate 3-5s.
4 Outfit/props/colors fixed; open wide 2s; prior last frame starts next; cut mid-action; keep direction.
5 One cloned voice, same settings, max 12 words/shot, 0.3s pauses, match mouths. Voice -14 LUFS, music -22 ducked 6dB, effects on contact.
6 Freeze vs sheet: face/freckles/coat/boots/proportions. Fail: seed+1, one change only. Deflicker, 12>24fps, 2x upscale last, 1080p CRF16 AAC 320k.
```

## Skor turnamen

| Kandidat | Konsistensi 35 | Sound 25 | Visual 15 | Reuse 15 | Clarity 10 | Total |
|---|---|---|---|---|---|---|
| F 3 cards (iterasi final) | 9.5 | 9.5 | 8.5 | 9.5 | 9.5 | **93.5** |
| Entry 2 (dense, pembanding) | 10 | 10 | 9.5 | 8 | 5.5 | 91.75 |
| A plain copy-paste | 9 | 9 | 8.5 | 9.5 | 9.5 | 90.5 |
| C never-change-5 | 9.5 | 9 | 8 | 8 | 9.5 | 89.25 |
| B fill-blank | 8 | 9.5 | 8.5 | 10 | 9 | 88.5 |
| G director | 9.5 | 9 | 8 | 8 | 8.5 | 88.25 |
| E five drifts | 9 | 9 | 8 | 8.5 | 9 | 87.75 |
| H no-LoRA | 8.5 | 9 | 8.5 | 8.5 | 9.5 | 87.25 |
| D first short | 8.5 | 9 | 8.5 | 6.5 | 9.5 | 84.25 |

Pairwise ringkas:
- F vs A: isi nyaris sama, F menang karena mempertahankan red
  backpack, 5 poses, ambience -28, eyeline dalam budget yang sama —
  struktur 3 kartu lebih hemat kata daripada 6 langkah bernomor.
- F vs C: C framing "never changed" kuat untuk konsistensi, tapi tanpa
  contoh shot terisi dan tanpa instruksi swap; reusability kalah.
- F vs B: B reusability tertinggi (blank), tapi karakter tidak konkret
  (tanpa hex/nilai nyata) — pemula bisa mengisi buruk; konsistensi,
  sumbu terberat, kalah.
- F vs G/E: G jargon shoot (cast/dailies) dan E format diagnosis
  menghabiskan char untuk framing, bukan instruksi; tanpa contoh.
- F vs H: H hanya jalur no-LoRA, re-roll cuma seed+1; ceiling
  konsistensi lebih rendah.
- F vs D: D paling konkret sebagai cerita, tapi terkunci satu short;
  reusability terendah.
- F vs entry 2: entry 2 menang isi mikro (lens, morphing di negative,
  inpaint, H.264, voice A/B, fix muddy) dan itu diakui. F menang
  clarity jauh (kalimat plain, spasi normal, "paste word for word",
  "no LoRA needed", "one change only", seed konkret 1000 + nomor shot
  bukan "base+shot#") dan reusability ("Copy these 3 cards; swap
  name/colors", kartu bisa ditempel terpisah). Dua sumbu teratas
  nyaris utuh: sheet 4 view/6 ekspresi/5 pose/mouth row, hex x2,
  freckles asimetris, ref 0.8/LoRA 25, voice clone setting sama,
  12 kata, 0.3s, -14/-22 ducked 6dB/-28, freeze vs sheet,
  seed+1/reference+0.1. Yang dikorbankan semua bobot rendah:
  lens, morphing, inpaint, codec name, voice A/B, fix muddy.

## Pilihan + iterasi

F diiterasi dari 967 ke 1.000 char: header jadi instruksi copy/swap,
"(no LoRA needed)" eksplisit, "one change only" di QC, "flat 2D
cartoon". Final verbatim di main.py (ENTRY), 1.000 char persis.
