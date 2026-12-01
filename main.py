#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun program/v1 entry.

Writes one short pitch (1-600 chars) to /output/entry.txt.

The pitch is a fixed, deterministic string: no input, no network, no
randomness, pure standard library. Protein math behind the numbers in
the text (per 100 g: Greek yogurt 10 g, flour 10 g, mozzarella 22 g,
Parmesan 38 g, chicken breast 31 g, turkey pepperoni 20 g):

    240 g yogurt    ->  24.0 g protein
    220 g flour     ->  22.0 g protein
    150 g mozzarella -> 33.0 g protein
     30 g Parmesan  ->  11.4 g protein
    200 g chicken   ->  62.0 g protein
     40 g pepperoni ->   8.0 g protein
    -------------------------------
    1000 g total    -> 160.4 g protein (claimed as 160 g; 20 g/slice x 8)
"""

import os

PITCH = (
    "Friday night, my gym-mad mate came over expecting a sad diet brick \u2014 "
    "then watched me build a whole kilo of pizza: "
    "Greek-yogurt dough (240g yogurt, 220g flour), 120g tomato sauce, "
    "150g mozzarella, 30g Parmesan, 200g grilled chicken, 40g turkey pepperoni. "
    "That\u2019s 160g protein in the kilo, 20g a slice \u2014 the protein IS the pizza, "
    "not a sprinkle on top, and the crust still comes out soft and chewy. "
    "Twenty minutes in a home oven, everything shop-bought. "
    "He took one bite, went quiet, then asked for the recipe \u2014 and a second slice. "
    "Bake it once and Friday-night pizza stops being the cheat meal."
)


def main() -> None:
    text = PITCH
    assert 1 <= len(text) <= 600, f"pitch is {len(text)} chars, must be 1-600"
    assert text.strip(), "pitch must not be only whitespace"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
