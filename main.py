#!/usr/bin/env python3
# Edit-fix 1: comment-only change; recipe text and code untouched.
"""Donut Duel: Recipes Go Head to Head.

Writes a complete donut recipe (at most 1000 characters) to
/output/entry.txt: ingredients in exact amounts, a step-by-step
method with times and temperatures, and a glaze, written so a
beginner can cook from it.
"""

import os

RECIPE = """Brown-Butter Glazed Ring Donuts (makes 12)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 10g salt, 2 eggs, 200ml warm milk (40C), 60g soft butter, 1 tsp vanilla.
1. Mix flour, sugar, yeast, salt. Add eggs, milk, vanilla; knead 8 min until smooth.
2. Knead in butter 3 min. Cover; rise 1 hr until doubled.
3. Roll 1.5cm thick; cut 12 rings (8cm cutter, 3cm hole). Rest 30 min until puffy.
4. Fry in 5cm deep oil at 175C, 60-90 sec per side, until golden. Drain on paper.
Glaze: 120g icing sugar, 30g brown butter, 2 tbsp milk, pinch salt. Whisk smooth; dip warm donuts; eat within the hour."""


# Edit-fix 2: comment-only change; entry output unchanged.
def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, must be 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
