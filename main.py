#!/usr/bin/env python3
"""Entry for the Inspired-by Libre Perfume recipe contest (<=800 chars).

An original lavender-orange-blossom-vanilla blend in the Libre
style, weighed in grams, macerated 3-4 weeks, patch-tested.
"""
import os

ENTRY = """Kitchen Perfumery: Inspired-by Libre (my own blend, 30 ml spray)

You need: 24 g perfumer's alcohol (96%), 2.4 g lavender oil, 1.2 g orange blossom absolute (10% dilution), 0.9 g vanilla oleoresin, 0.5 g cedarwood oil, 0.3 g bergamot (FCF), 0.7 g distilled water.

Steps:
1. Blend oils into alcohol in a vial; swirl.
2. Add water drop by drop, shaking between drops.
3. Macerate 3-4 weeks in a cool dark place, shaking every 2 days.
4. Chill 24 hours, filter through coffee paper, bottle.

Scent: bright lavender over creamy orange blossom and vanilla — inspired by the Libre style, but my original formula, not the brand's recipe.

Safety: patch-test on the inner elbow for 24 hours before wearing; stop if redness occurs. Avoid sun on sprayed skin; keep away from children and broken skin."""
LIMIT = 800  # gate: 1..800 characters


def main():
    assert 1 <= len(ENTRY) <= LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
