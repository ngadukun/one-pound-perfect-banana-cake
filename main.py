#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

A short, original recipe: exactly one pound (454 g) of very ripe
bananas goes in, and one moist, golden loaf comes out. Run it and it
prints the recipe, with quantities you can scale up or down.
"""

BANANA_GRAMS = 454  # one pound of peeled, very ripe bananas

INGREDIENTS = [
    ("very ripe bananas, peeled", 454, "g"),
    ("unsalted butter, melted and cooled", 115, "g"),
    ("caster sugar", 150, "g"),
    ("large eggs", 2, ""),
    ("vanilla extract", 1, "tsp"),
    ("plain flour", 190, "g"),
    ("baking soda", 1, "tsp"),
    ("fine salt", 0.5, "tsp"),
    ("ground cinnamon", 0.5, "tsp"),
    ("chopped walnuts or dark chocolate chips (optional)", 60, "g"),
]

METHOD = [
    "Heat the oven to 175 C (350 F). Butter and line a 900 g loaf tin.",
    "Mash the bananas in a large bowl until mostly smooth, with a few small lumps left.",
    "Stir in the melted butter, then the sugar, eggs and vanilla.",
    "Sift the flour, baking soda, salt and cinnamon over the bowl and fold until just combined.",
    "Fold in the walnuts or chocolate chips, if using them.",
    "Scrape the batter into the tin, level the top, and bake 55-65 minutes until a skewer comes out clean.",
    "Cool in the tin for 10 minutes, turn out, and cool fully before slicing.",
]

TIPS = [
    "The bananas should be soft and heavily speckled, almost black -- that is where the sweetness comes from.",
    "Do not overmix once the flour goes in, or the crumb turns tough.",
    "If the top browns too fast, lay foil loosely over the tin for the last 15 minutes.",
]


def scale(factor):
    """Return the ingredient list scaled by factor (1 = one pound of bananas)."""
    rows = []
    for name, amount, unit in INGREDIENTS:
        rows.append((name, round(amount * factor, 1), unit))
    return rows


def print_recipe(factor=1.0):
    print("ONE POUND, ONE PERFECT BANANA CAKE")
    print("=" * 36)
    print()
    print("Ingredients (for %.0f lb of bananas):" % factor)
    for name, amount, unit in scale(factor):
        qty = ("%g" % amount) if amount == int(amount) else str(amount)
        print("  - %s" % " ".join(p for p in (qty, unit, name) if p))
    print()
    print("Method:")
    for i, step in enumerate(METHOD, 1):
        print("  %d. %s" % (i, step))
    print()
    print("Tips:")
    for tip in TIPS:
        print("  * %s" % tip)
    print()
    print("Makes one loaf. Best on day two, toasted, with salted butter.")


if __name__ == "__main__":
    print_recipe()
