"""Iced matcha latte recipe entry, weighed entirely in grams.

Ratio reasoning: four grams of ceremonial matcha whisked into sixty
grams of water makes a concentrate strong enough to stay vivid after
it meets 180 grams of cold milk and a full glass of ice. Simple syrup
is chosen over honey because it dissolves instantly in cold milk, and
the water is capped at 75 degrees so the tea stays sweet instead of
turning bitter. A length assert keeps the whole recipe inside the
500-character entry gate if the wording is ever revised.
"""

import os
from pathlib import Path

MATCHA_RECIPE = (
    "Iced Matcha Latte (1 glass)\n"
    "4g ceremonial matcha, 60g water, 180g cold milk, 12g simple syrup, 120g ice.\n"
    "1. Sift matcha into a bowl; add water at 75°C and whisk fast in a W motion for 20 seconds until glossy and foamy.\n"
    "2. Stir syrup into milk, pour over ice in a tall glass.\n"
    "3. Slowly pour matcha over the back of a spoon so it layers on top; stir before drinking.\n"
    "Tip: 75°C, never boiling — hotter water makes ceremonial matcha bitter."
)
MATCHA_CHARACTER_LIMIT = 500


def pour_matcha_entry() -> Path:
    """Persist the weighed matcha recipe to the output directory."""
    assert len(MATCHA_RECIPE) <= MATCHA_CHARACTER_LIMIT, (
        f"matcha recipe runs {len(MATCHA_RECIPE)} chars, "
        f"beyond the {MATCHA_CHARACTER_LIMIT}-char allowance"
    )
    output_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_folder.mkdir(parents=True, exist_ok=True)
    recipe_file = output_folder / "entry.txt"
    recipe_file.write_text(MATCHA_RECIPE, encoding="utf-8")
    return recipe_file


if __name__ == "__main__":
    pour_matcha_entry()
