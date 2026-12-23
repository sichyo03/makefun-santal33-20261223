#!/usr/bin/env python3
"""Write a beginner Santal 33-inspired kitchen-table perfume recipe."""

import os
from pathlib import Path

RECIPE = """Santal 33-Inspired Kitchen Perfume (100 g, beginner)
Inspired by Santal 33, not the original formula. Fragrance is 22 g of the 100 g batch; sandalwood leads, iris/violet soften, leather/papyrus dry it.
Perfumer's alcohol 78.0 g
Sandalwood fragrance oil 7.0 g
Ambroxan powder (dissolve first) 5.0 g
Cedarwood oil 3.5 g
Iris (orris) butter 2.0 g
Leather accord 1.5 g
Cardamom oil 1.2 g
Papyrus accord 1.0 g
Violet accord 0.8 g
Total: 100.0 g.
1. Tare a clean glass bottle on a 0.1 g kitchen scale; weigh each ingredient.
2. Add alcohol and ambroxan powder; cap and swirl until fully dissolved, no grains.
3. Add sandalwood, cedar, leather and papyrus accords; shake 30 seconds.
4. Add iris, violet and cardamom last; shake again, seal, label with date.
5. Macerate 14 days in a cool dark place, shaking briefly each day; rest 1 day, test on paper, then use.
Patch test: one drop on inner elbow, wait 24 hours, stop if irritation. Keep away from flame and eyes.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, f"recipe length {len(RECIPE)} out of range"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
