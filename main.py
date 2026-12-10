#!/usr/bin/env python3
"""Donut Duel entry: writes one complete donut recipe to /output/entry.txt.

The recipe is a single fixed text. It is printed verbatim so the program
is deterministic: the same bytes on every run.
"""

import os

RECIPE = """BROWN-BUTTER BRIOCHE DONUTS WITH GULA MELAKA GLAZE - makes 12.

TANGZHONG: whisk 30 g bread flour into 150 ml milk in a pan; cook on medium, stirring, 2 min until thick (65C). Cool 10 min.
DOUGH: 470 g bread flour, 60 g sugar, 7 g instant yeast, 8 g fine salt, 2 large eggs (100 g), 60 ml warm milk (35C), 60 g brown butter, cooled, 1 tsp vanilla.
1. Whisk warm milk, yeast and 1 tbsp of the sugar; rest 10 min until foamy.
2. Mix flour, sugar, salt, eggs, vanilla, tangzhong and yeast mix; knead 8 min. Add brown butter in 3 parts; knead 7 min until smooth and stretchy.
3. Cover; proof 60-75 min at 26C until doubled.
4. Roll 1.5 cm thick; cut 8 cm rings with a 2.5 cm hole. Proof 30-40 min until puffy and springy.
5. Fry in oil at 175C, 60-75 sec per side, until deep gold. Drain on a rack 2 min.
GLAZE: melt 120 g chopped gula melaka with 30 ml hot water; whisk in 100 g icing sugar and a pinch of salt until smooth. Dip donut tops; sprinkle 20 g toasted coconut. Eat warm, within 4 hours."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = RECIPE.strip() + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
