"""After-Dark Coffee Vanilla: a beginner kitchen-perfumery recipe.

Writes the single recipe text (965 characters, inside the 1000-character
gate) to entry.txt in the output directory for the competition harness.
"""

import os

TEXT = """After-Dark Coffee Vanilla (inspired by Black Opium's public notes) - 30.00 g batch, about 16% fragrance.

Weigh on a 0.01 g scale, grams:
Perfumer's alcohol (96% ethanol) 25.20
Vanilla absolute 1.20
Coffee CO2 extract 0.90
Cedarwood oil 0.60
Pear accord, 10% in alcohol 0.60
Jasmine absolute 0.45
Orange blossom absolute 0.45
Patchouli oil 0.45
Pink pepper CO2 0.15

Method: 1) In a clean glass bottle, weigh patchouli, cedarwood, vanilla and coffee; swirl. 2) Add jasmine and orange blossom, then pear and pink pepper. 3) Add alcohol, cap, shake 30 seconds. 4) Label with date; macerate 3 weeks in a cool, dark cupboard, shaking gently daily in week 1. Rest 2 days, then decant to a spray bottle, leaving sediment behind.

Safety: Flammable - no flames, ventilate, wear gloves, keep from eyes, children and broken skin. Check each supplier's IFRA/skin limits first. Patch-test one spray inside the elbow, wait 24 hours, stop if redness, itching or burning occurs.
"""


def main() -> None:
    """Write the recipe text to the output directory."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The length gate permits 1 to 1000 characters; fail loudly if it is ever exceeded.
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
