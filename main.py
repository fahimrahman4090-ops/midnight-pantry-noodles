"""Midnight Pantry Rescue — Crispy Chilli-Garlic Noodles.

Entry for make.fun bounty
``u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9``.

The recipe card is assembled from structured parts (title, ingredients,
numbered steps, pro tip) so quantities and step order stay easy to audit,
then written to ``/output/entry.txt`` in the make.fun gate format
(plain text, at most 1000 characters; the card itself targets 600-950).
Pure standard library, no external assets.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 1000

TITLE = "MIDNIGHT PANTRY RESCUE: CRISPY CHILLI-GARLIC NOODLES (serves 1, 8 minutes)"

# Exact amounts first: a midnight cook should never have to guess.
INGREDIENTS = (
    "80g dry instant noodles",
    "2 tbsp neutral oil",
    "3 garlic cloves finely sliced",
    "1 tsp chilli flakes",
    "1 tbsp soy sauce",
    "1 tsp sugar",
    "1 tsp vinegar",
    "2 tbsp hot noodle water",
    "1 spring onion sliced (or 1 tsp dried onion)",
)

# Timings are the recipe: garlic pale gold, chilli bloomed off the heat,
# and the starchy water turning oil into a clinging sauce.
STEPS = (
    "Boil noodles 2 minutes, just shy of done. Save a mug of the water, drain.",
    "Cold pan: oil + garlic, medium heat 90 seconds until pale gold, never brown.",
    "Off the heat, stir in chilli flakes 10 seconds so they bloom, not burn.",
    "Add soy, sugar, vinegar and 2 tbsp noodle water; it should sizzle and gloss.",
    "Noodles in, toss 45 seconds on high heat until every strand shines and edges crisp slightly.",
    "Spring onion on top. Eat straight from the pan, standing up, like you meant it.",
)

PRO_TIP = (
    "Pro tip: the 2 tbsp of starchy noodle water is the sauce — skip it and "
    "the oil pools; add it and it clings."
)


def build_entry() -> str:
    """Assemble the recipe card exactly as it will be judged."""
    lines = [TITLE, "You need: " + ", ".join(INGREDIENTS) + "."]
    lines.extend(f"{number}. {step}" for number, step in enumerate(STEPS, start=1))
    lines.append(PRO_TIP)
    return "\n".join(lines)


def main() -> None:
    entry = build_entry()
    # Fail loudly rather than submit a card the gate would reject.
    if not 600 <= len(entry) <= 950 or len(entry) > MAX_CHARS:
        raise ValueError(f"recipe card is {len(entry)} chars, outside the gate window")
    if len(STEPS) != 6:
        raise ValueError(f"expected 6 steps, found {len(STEPS)}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
