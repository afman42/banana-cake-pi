import os

text = """Banana Butter Cake
Makes 2 cakes.
Ingredients: 1 lb (454 g) plain flour; 1 lb (454 g) soft unsalted butter; 1 lb (454 g) sugar; 1 lb (454 g) eggs, weighed without shells (about 9 large); 1 lb (454 g) peeled very ripe bananas, mashed; 4 tsp baking powder; 1/2 tsp salt; 2 tsp vanilla.
1. Heat oven to 170 C/340 F. Grease two 23 cm tins, 5 cm deep; line bases with baking paper.
2. Beat butter and sugar 4 minutes until pale and fluffy. Beat in eggs gradually, then bananas and vanilla. Mix flour, baking powder and salt; gently stir in until no dry flour remains.
3. Divide evenly between tins; level tops. Bake 45-60 minutes until a centre skewer has moist crumbs, not wet batter. Cool in tins 15 minutes, then on a rack.
Variations: 1) Stir in 100 g walnuts. 2) Stir in 100 g dark chocolate chips.
Tips: 1) For a moist crumb, check at 45 minutes. 2) For an even rise, use room-temperature eggs. 3) For bold banana flavour, use very spotted bananas.
"""

assert 1 <= len(text) <= 1000
assert "454" in text
assert text.strip()
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as entry:
    entry.write(text)
