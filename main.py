"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes the complete classic banana cake recipe (one pound each of
flour, butter, sugar, eggs and very ripe bananas, every amount repeated
in grams, with mixing and baking steps, two variations and three
fail-proof tips) to /output/entry.txt. The recipe text must stay within
the competition gate of 1-1000 characters, so the program asserts that
bound before writing.
"""

import os

TEXT = """Banana cake: a soft buttery crumb, banana freckles and a thin golden crust.
1. Heat oven to 350°F/175°C. Grease and line two 9x2-inch round pans.
Plain flour 1 lb (454 g); soft unsalted butter 1 lb (454 g); sugar 1 lb (454 g); shelled eggs 1 lb (454 g); peeled very ripe bananas 1 lb (454 g).
2. Whisk flour with 2 tsp (8 g) baking powder and 1/2 tsp (3 g) salt. Mash bananas.
3. Cream butter and sugar 4 min until pale and fluffy; scrape bowl. Beat in room-temperature eggs in 8 portions over 4 min, then 2 tsp (8 g) vanilla.
4. Fold flour in thirds, alternating with banana in halves, about 1 min, until no flour shows. Divide equally; level.
5. Bake side by side on middle rack 45-55 min: golden, centre skewer has moist crumbs, no batter. Cool 15 min; turn onto rack.
Vary: fold in 80 g toasted walnuts OR 80 g dark chocolate chips.
Tips: stop baking at moist crumbs to prevent drying; weigh batter equally for even rise; use fragrant, brown-freckled bananas for full banana flavour."""

# Competition gate: entry.txt must be UTF-8 text of 1 to 1000 characters.
assert 1 <= len(TEXT) <= 1000, f"recipe is {len(TEXT)} characters, outside 1-1000"

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
