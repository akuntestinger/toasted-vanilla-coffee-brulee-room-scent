"""Write the toasted vanilla-coffee brûlée room scent recipe to entry.txt.

A toast-first simmer pot: coffee, dark brown sugar, cocoa and salt are
dry-toasted 45 seconds until the sugar just glistens, then simmered with
water, orange peel and cardamom; vanilla powder goes in off the heat.
Room scent only, no skin application, no flammable solvents.
"""

import os
from pathlib import Path

ENTRY = """Toasted Vanilla-Coffee Brûlée — Room Scent Only
Ingredients: 750 ml water; 1.5 tbsp medium-ground coffee; 1 tbsp dark brown sugar; 1.5 tsp pure vanilla powder; peel of 1/2 orange, pith removed; 2 green cardamom pods, cracked; 0.5 tsp cocoa powder; 1/8 tsp fine salt.
1. Dry-toast coffee, sugar, cocoa and salt in a saucepan over medium-low heat for 45 seconds, stirring, until sugar just glistens.
2. Add water, orange peel and cardamom. Boil, then simmer uncovered on the lowest heat for 20 minutes.
3. Remove from heat and stir in vanilla powder; return to the lowest simmer for up to 1 hour, topping up 250 ml at a time.
Scent: warm crème brûlée over fresh coffee — vanilla caramel softens the roast, orange lifts it, cardamom leaves a gentle spice. Room scent only; do not apply to skin."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, f"entry length {len(ENTRY)} outside 1..800 gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if output_dir.exists() and not output_dir.is_dir():
        raise NotADirectoryError(f"output path is not a directory: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
