"""Write the judged banana-cake recipe to /output/entry.txt."""

from pathlib import Path

ENTRY = """Five-Pound Banana Cake
Judge, when bananas go black and sweet, bake this: gold crust, tender crumb, banana throughout.
1 lb (454g) each flour, soft butter, sugar, eggs (8-9, shelled), very ripe bananas (peeled); plus 2 tsp baking powder, 1 tsp salt, 2 tsp vanilla.
1 Heat oven 325°F/165°C; line two 9x5in loaf pans.
2 Whisk flour/baking powder/salt. Mash bananas thick, lumpy.
3 Beat butter+sugar 3-4 min till pale/fluffy; beat eggs in one by one, then vanilla.
4 Fold in half flour, banana, then rest, just till no dry streaks. Split into pans; level.
5 Bake 65-75 min till risen, gold, springy; skewer: moist crumbs, not wet batter. Cool 15 min in pans, then rack.
Variations: A fold in 150g toasted walnuts+1 tsp cinnamon (crunch/warmth). B marble in 120g melted dark chocolate+1 tsp espresso (bittersweet swirl).
Tips: Moist-black bananas; stop at moist crumbs, overbaking dries it. Rise-room-temp butter/eggs, well creamed, trap air. Flavour-rest overnight; banana deepens, centre pudding-soft."""


def main() -> None:
    # Gate: UTF-8 text, 1..1000 characters, not only white space.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry length {len(ENTRY)} outside gate")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
