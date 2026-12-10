"""Baccarat Rouge 540 home recipe entry.

Writes one short DIY inspired-by recipe to /output/entry.txt, following the
program/v1 protocol: the entrypoint writes exactly one text file.
"""

import os
from pathlib import Path

RECIPE = """DIY BACCARAT ROUGE 540 — inspired-by home blend (30 ml eau de parfum)

YOU NEED, in drops (perfume suppliers: Perfumer's Apprentice, Etsy): saffron absolute 3, jasmine sambac absolute 6, amberwood 8, ambergris tincture 10% 10, fir balsam absolute 4, cedarwood Virginia 6, sugar cane absolute 3, ambroxan 10% 12, oakmoss absolute 10% 2 — plus perfumer's alcohol, 30 ml amber glass bottle.

BLEND — base first, then heart, then top: fir balsam, cedar, sugar cane, ambroxan, oakmoss; amberwood, ambergris; saffron, jasmine. Swirl, rest 10 min. 54 drops is about 2.7 ml of concentrate.

DILUTE: top up with perfumer's alcohol to 30 ml — about 9%, eau de parfum strength.

MACERATE: cap, shake gently, keep cool and dark for 4 weeks (2 weeks minimum). Ready when the alcohol edge is gone and the saffron-amber sweetness rounds out; check weekly.

WEAR & STORE: patch-test on your inner arm 24 hours first. Two sprays on wrists and neck. Keep capped, cool and dark; use within 12 months."""


def main() -> None:
    # The gate requires 1-1000 characters of non-whitespace UTF-8 text.
    # Fail loudly here instead of writing an entry the scorer would refuse.
    if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
        raise ValueError(f"recipe is {len(RECIPE)} characters, outside the 1-1000 gate")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
