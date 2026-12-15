#!/usr/bin/env python3
"""One Formula, Same Face — a reusable AI image prompt that keeps one face.

Design idea
-----------
Generative image models drift: ask for the same character twice and you get
two cousins, not one person. This entry fights drift by splitting the prompt
into parts that must never change and parts that are allowed to change.

1. Face lock. The FACE block is a verbatim identity string: bone structure,
   eye spacing and colour, two asymmetric anchors (a mole on the left cheek
   and a scar through the right brow), skin, and the M-shaped hairline. It is
   pasted word for word into every generation, together with front /
   three-quarter / profile references and a face-ID weight of 0.8. Asymmetric
   anchors matter most, because they are easy to check and hard to fake.

2. Style and light lock. The STYLE+LIGHT block is also verbatim: matte
   gouache with dry-brush grain, a closed four-colour palette, no gradients,
   a soft warm key from the left and a cool rim from the right. Locking light
   direction and palette stops the model from "re-lighting" the face into a
   different person.

3. Slot reuse. Everything else is a slot in one template: pose, wardrobe,
   scene, and camera. Only the scene slot changes between pictures, so a new
   image is made by filling one blank, never by rewriting the identity.
   Swapping the whole FACE block is the only sanctioned way to recast.

4. Three scenes prove reuse. A bookshop door with a parcel, a night tram
   with chin on hand, and a dawn rooftop watering tomatoes: different place,
   time, and action, same woman. If the formula holds across those three,
   it holds anywhere.

5. Check list, pass or fail. Each output is judged on visible anchors:
   mole left plus scar right, wide-set grey-green eyes, M hairline, warm key
   from the left with cool rim, four colours only with grain, five fingers.
   A failure is rejected, not patched: raise face-ID, restore the verbatim
   blocks, and reroll. Editing FACE to fit a scene is how drift starts.

The program writes the formula to /output/entry.txt, keeping it within the
contest limits of 1-1000 UTF-8 characters and non-blank.
"""

import sys
from pathlib import Path

ENTRY = """ONE FORMULA, SAME FACE
FACE verbatim: 'Mara Voss,34,long oval face,wide-set grey-green almond eyes,straight brows,narrow nose,mole left cheek,full lower lip,scar through right brow,olive skin,pore texture,black centre-part collarbone hair,M hairline' +ref front/3-4/profile,face-ID .8.
STYLE+LIGHT verbatim: 'matte gouache,dry-brush grain,ink navy/ochre/rust/bone,no gradients;soft key 45° left,3200K warm,cool rim right,low contrast,teal-grey shadows'
TEMPLATE: [FACE]+[STYLE+LIGHT]+[pose=3/4,gaze lens]+[wardrobe=rust coat]+[scene=___]+[camera=50mm waist-up] Neg:'new face,age change,extra mole,plastic skin,neon' Swap FACE only to recast.
SCENES (slots only change): 1 bookshop door,with parcel 2 night tram,chin on hand 3 dawn rooftop,watering tomatoes
CHECK pass/fail: mole left+scar right brow? grey-green wide-set eyes? M hairline? key left,warm skin,cool rim? 4 colours only,grain visible? hands 5 fingers? Fail=reject: ↑face-ID,restore verbatim,reroll—never edit FACE for a scene."""

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    """Raise ValueError unless text satisfies the contest limits.

    Checks non-blank content, the 1-1000 character window, and that the
    text round-trips through UTF-8 unchanged (the degree sign, the up
    arrow, and the em dash in the formula must survive encoding).
    """
    if not text.strip():
        raise ValueError("entry is blank")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(f"entry has {count} characters, need {MIN_CHARS}-{MAX_CHARS}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")
    return count


def write_and_verify(text):
    """Write text to OUTPUT_PATH, then read it back and compare exactly.

    A silent truncation or encoding swap would corrupt the verbatim FACE
    block, so the bytes on disk are decoded and compared character for
    character with the source before success is reported.
    """
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(text.encode("utf-8"))
    on_disk = OUTPUT_PATH.read_bytes().decode("utf-8")
    if on_disk != text:
        raise ValueError(
            f"read-back mismatch: wrote {len(text)} characters, "
            f"read back {len(on_disk)}"
        )


# Anchors that must survive any future edit of ENTRY: the two asymmetric
# face marks, the eye description, the hairline, and the scene slot.
REQUIRED_MARKERS = (
    "mole left cheek",
    "scar through right brow",
    "wide-set grey-green almond eyes",
    "M hairline",
    "[scene=___]",
    "never edit FACE for a scene",
)


def check_markers(text):
    """Raise ValueError naming any required anchor missing from text."""
    missing = [marker for marker in REQUIRED_MARKERS if marker not in text]
    if missing:
        raise ValueError(f"entry is missing required markers: {missing}")


def main():
    try:
        count = validate(ENTRY)
        check_markers(ENTRY)
        write_and_verify(ENTRY)
    except ValueError as exc:
        print(f"error: invalid entry: {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"error: cannot write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH} ({count} characters, verified by read-back)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
