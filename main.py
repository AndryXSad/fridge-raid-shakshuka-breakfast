"""Fridge Raid Breakfast entry: write the recipe text to entry.txt.

Reads nothing from the environment or the network. The recipe text is
embedded below; the program only writes it to $MAKEFUN_OUTPUT_DIR
(or /output when that variable is unset) as entry.txt.
"""

import os
from pathlib import Path

RECIPE = """Fridge-Raid Shakshuka on Toast — ~28g protein, 10 minutes, one pan.

You need (1 serving):
- 3 eggs
- 1 big handful frozen peppers & onions (about 150g)
- 1 slice bread
- 4 tbsp Greek yogurt (about 60g)
- 1 tsp oil, chilli flakes, salt & pepper

1. Heat the oil in a pan on medium-high. Tip in the frozen veg straight from the bag and fry 3 minutes, until the edges char and the pan is dry again. A pinch of smoked paprika now, if you have it, makes the whole pan smell like a cafe.
2. Season well, push the veg to the sides, and crack all three eggs into the middle. Lid on — a plate works — and cook 3 minutes, until the whites set and the yolks stay runny.
3. While the eggs cook, toast the bread. Slide the eggs and veg onto the toast, dollop the yogurt on top, and shower with chilli flakes.
Hot, charred veg and runny yolk against cool yogurt — the best thing your freezer ever did."""

# Protein check (rough, honest): 3 eggs ~18g + 60g Greek yogurt ~6g
# + 1 slice bread ~4g = ~28g per serving. Time check: 3 min veg
# + 3 min eggs (toast runs in parallel) = about 7 minutes, inside 10.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
