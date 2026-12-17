recipe = """Iced Matcha Latte (grams)
4 g ceremonial matcha, 50 g water at 75°C, 170 g cold milk, 10 g honey, 120 g ice.
1. Sift matcha into a bowl.
2. Add 75°C water; whisk fast in a W for 20 seconds until glossy and foamy. Tip: never boiling — hotter water scorches matcha bitter; 50 g keeps it strong through milk and melting ice.
3. Stir honey into the warm matcha to dissolve, then pour milk over ice in a tall glass.
4. Float matcha slowly over a spoon for a green layer; stir once, drink cold."""
print(recipe)
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(recipe + "\n")
except OSError:
    pass
