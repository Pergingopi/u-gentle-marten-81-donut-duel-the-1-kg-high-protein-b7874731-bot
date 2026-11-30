#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes the recipe entry to <output>/entry.txt.

The output directory is taken from the OUTPUT_DIR environment variable,
or from the first command-line argument, defaulting to /output.

The recipe is held as structured data (a header, an ingredients table,
method steps, glazes and tips) and assembled into the entry text by the
builder functions below, so the text can be checked section by section
while the published entry stays exactly the same.
"""

import os
import shutil
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Recipe data
# ---------------------------------------------------------------------------

TITLE = "1-KG HIGH-PROTEIN DONUTS"
YIELD = "makes 24, ~75 g each"
TAGLINE = "Golden rings, crisp outside, cloud-soft inside."

# Each ingredient is (amount, unit, name, note); note is None when absent.
# Amounts are baker's math for 1 kg of high-protein flour.
INGREDIENTS = [
    ("1000", "g", "high-protein flour", None),
    ("15", "g", "instant yeast", None),
    ("120", "g", "sugar", None),
    ("15", "g", "salt", None),
    ("2", "", "eggs", "(~100 g)"),
    ("450", "ml", "warm milk", "(35\u00b0C)"),
    ("80", "g", "soft butter", None),
]

# One sentence per method step, in the order they are done.
METHOD_STEPS = [
    "Mix flour, milk and eggs; rest 20 min (autolyse).",
    "Add yeast, sugar and salt; knead 10\u201312 min until smooth and stretchy.",
    "Knead in the butter; rest 1\u20131.5 hrs in a warm spot until doubled.",
    "Roll 1.5 cm thick, cut rings, rest 30\u201345 min until puffy.",
    "Fry at 175\u00b0C, 1\u20132 min per side, until deep golden; drain on paper.",
]

# Each glaze is (name, body); the body is the topping as written.
GLAZES = [
    ("Vanilla", "150 g icing sugar, 3 tbsp milk, 1 tsp vanilla"),
    ("Cinnamon sugar", "toss warm donuts in 100 g sugar + 2 tsp cinnamon"),
]

# Each tip is one sentence, without its trailing full stop.
TIPS = [
    "Autolyse lets strong flour fully hydrate, for a softer crumb",
    "Rest the dough 10 min before rolling or it springs back",
    "Stop kneading at windowpane \u2014 over-kneading strong flour makes tough donuts",
]

# ---------------------------------------------------------------------------
# Builders: assemble the structured data into the exact entry text.
# ---------------------------------------------------------------------------


def format_ingredient(amount: str, unit: str, name: str, note) -> str:
    """Render one ingredient row, e.g. '450 ml warm milk (35\u00b0C)'."""
    text = f"{amount} {unit} {name}" if unit else f"{amount} {name}"
    if note:
        text += f" {note}"
    return text


def build_header() -> str:
    return f"{TITLE} \u2014 {YIELD}\n{TAGLINE}"


def build_ingredients() -> str:
    items = ", ".join(format_ingredient(*row) for row in INGREDIENTS)
    return f"Ingredients: {items}."


def build_method() -> str:
    return " ".join(METHOD_STEPS)


def build_glazes() -> str:
    parts = [f"({i}) {name} \u2014 {body}." for i, (name, body) in enumerate(GLAZES, 1)]
    return "Glazes: " + " ".join(parts)


def build_tips() -> str:
    parts = [f"({i}) {tip}." for i, tip in enumerate(TIPS, 1)]
    return "Tips: " + " ".join(parts)


def build_entry() -> str:
    sections = [
        build_header(),
        build_ingredients(),
        build_method(),
        build_glazes(),
        build_tips(),
    ]
    return "\n\n".join(sections) + "\n"


ENTRY = build_entry()


def resolve_output_dir() -> Path:
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path("/output")


def clear_contents(directory: Path) -> None:
    """Remove only the contents of the directory, never the directory itself."""
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> int:
    if not (1 <= len(ENTRY) <= 1000) or not ENTRY.strip():
        raise SystemExit("entry must be 1-1000 non-whitespace characters")

    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    clear_contents(out_dir)

    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
