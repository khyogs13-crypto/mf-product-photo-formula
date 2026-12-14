#!/usr/bin/env python3
"""Swap-Two-Words Studio Shot: one reusable product-photo prompt formula.

The template locks every photographic decision as a named slot with a
shootable default, so a seller only swaps [PRODUCT] and [FINISH].
The filled example resolves every slot for one specific small product.
"""

import os

TEXT = (
    "FORMULA (swap [PRODUCT]+[FINISH]): 'Studio e-commerce photo of "
    "[PRODUCT] in [FINISH], centered on seamless matte "
    "[BACKGROUND: white/soft-beige] backdrop; [LIGHTING: softbox 45° "
    "upper-left, white bounce right, soft contact shadow]; [ANGLE: eye-level "
    "three-quarter]; [LENS: 85mm, f/8, tack-sharp texture/label, true "
    "color]; [STYLE: clean premium catalog, fills 70% of square frame, "
    "no hands/props/text/reflections].'\n"
    "EXAMPLE: 'Studio e-commerce photo of a 350ml speckled sage ceramic "
    "mug in matte glaze, centered on seamless matte soft-beige "
    "backdrop; softbox 45° upper-left, white bounce right, soft contact "
    "shadow; eye-level three-quarter; 85mm, f/8, tack-sharp glaze "
    "texture, true color; clean premium catalog, fills 70% of square "
    "frame, no hands/props/text/reflections.'"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 780 characters, not only white space.
    # Brief: formula plus filled example, under 120 words in all.
    assert TEXT.strip(), "entry text must not be blank"
    assert 1 <= len(TEXT) <= 780, f"gate: {len(TEXT)} chars, need 1-780"
    assert len(TEXT.split()) < 120, f"brief: {len(TEXT.split())} words"
    for slot in ("[PRODUCT]", "[FINISH]", "[BACKGROUND:", "[LIGHTING:",
                 "[ANGLE:", "[LENS:", "[STYLE:", "EXAMPLE:"):
        assert slot in TEXT, f"missing slot {slot}"

    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "entry.txt")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(TEXT)

    print(TEXT)
    print(f"\n[{len(TEXT)} chars, {len(TEXT.split())} words -> {out}]")


if __name__ == "__main__":
    main()
