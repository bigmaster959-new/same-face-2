# One Formula, Same Face

[![One Formula, Same Face](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![Rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/bigmaster959-new/same-face-2/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![Reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/bigmaster959-new/same-face-2/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A reusable AI image prompt formula that keeps the same face across scenes.

The trick is splitting the prompt into locked blocks and open slots. The
FACE block (identity, asymmetric anchors like the mole on the left cheek and
the scar through the right brow, hairline, skin) and the STYLE+LIGHT block
(matte gouache, four-colour palette, warm key from the left, cool rim from
the right) are pasted verbatim into every generation. Only the scene slot
changes, so Mara Voss can stand at a bookshop door, ride a night tram, or
water tomatoes on a dawn rooftop without turning into a different person.
A pass/fail checklist judges each output on visible anchors; failures are
rejected and rerolled, never patched by editing the face.

## Usage

```bash
python3 main.py
```

This writes the formula to `/output/entry.txt` (UTF-8, 1-1000 characters),
reads it back to verify, and prints the character count and the full text.
To recast the character, swap the FACE block only; to make a new picture,
fill the `[scene=___]` slot only.
