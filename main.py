#!/usr/bin/env python3
"""One-kilogram high-protein pizza pitch — make.fun program/v1 entry.

Running this file writes a single fixed pitch to /output/entry.txt.
There is no input, no randomness and no network access: the text is
assembled from the sentence parts below and is identical on every run.

Why the numbers in the pitch hold up (protein per 100 g of ingredient):
Greek yogurt 10 g, flour 10 g, mozzarella 22 g, Parmesan 38 g,
chicken breast 31 g, turkey pepperoni 20 g. Weighed out for the pie —
240 g yogurt, 220 g flour, 150 g mozzarella, 30 g Parmesan, 200 g
chicken, 40 g pepperoni — the toppings and dough land at roughly
160 g of protein across exactly 1,000 g of pizza, i.e. 20 g per slice
when cut into eight.
"""

from pathlib import Path

OUTPUT_FILE = Path("/output/entry.txt")

# The pitch, one list item per sentence. build_pitch() joins them with
# single spaces, which reproduces the entry text exactly.
SENTENCES = (
    "Friday night, my gym-mad mate came over expecting a sad diet brick — "
    "then watched me build a whole kilo of pizza: Greek-yogurt dough "
    "(240g yogurt, 220g flour), 120g tomato sauce, 150g mozzarella, "
    "30g Parmesan, 200g grilled chicken, 40g turkey pepperoni.",
    "That’s 160g protein in the kilo, 20g a slice — the protein IS the "
    "pizza, not a sprinkle on top, and the crust still comes out soft "
    "and chewy.",
    "Twenty minutes in a home oven, everything shop-bought.",
    "He took one bite, went quiet, then asked for the recipe — and a "
    "second slice.",
    "Bake it once and Friday-night pizza stops being the cheat meal.",
)


def build_pitch() -> str:
    """Return the full pitch text."""
    return " ".join(SENTENCES)


def check_pitch(text: str) -> None:
    """Fail loudly if the pitch ever drifts outside the entry rules."""
    if not 1 <= len(text) <= 600:
        raise SystemExit(f"pitch must be 1-600 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("pitch must not be blank")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    pitch = build_pitch()
    check_pitch(pitch)
    payload = pitch.encode("utf-8")
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_bytes(payload)
    # Drift guard: read the file back and refuse to succeed unless the
    # bytes on disk are exactly the payload we meant to write.
    if OUTPUT_FILE.read_bytes() != payload:
        raise SystemExit("entry.txt does not match the pitch payload")


if __name__ == "__main__":
    main()
