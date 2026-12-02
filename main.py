"""One Pound, One Perfect Banana Cake.

Writes the recipe text to entry.txt inside MAKEFUN_OUTPUT_DIR.
Pure stdlib, no network, no absolute paths.
"""

import os
import sys

RECIPE = """ONE-POUND BANANA CAKE
1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 8), very ripe bananas (4-5, black-skinned). Heat oven to 180C (160C fan/350F). Grease and line a 9-inch round tin.
1. Cream butter and sugar 4-5 min until pale. 2. Beat in eggs one at a time. 3. Mash bananas well. 4. Fold in flour in two batches, then bananas, until just combined. 5. Bake 55-65 min until deep gold; a skewer comes out clean and the top springs back. Cool 15 min in the tin, then on a rack.
Dense, buttery crumb, smelling of caramelised banana and vanilla.
VARIATIONS: Add 100 g dark chocolate chips and cinnamon for a spiced loaf. Or split into layers with cream-cheese frosting.
TIPS: (1) Moist crumb: use bananas so ripe they smell like toffee; underripe fruit bakes dry. (2) Even rise: weigh flour, never scoop it, and don't open the oven before 45 min or it sinks. (3) Banana flavour: mash half to a puree, slice the rest, so flavour runs through every bite.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
