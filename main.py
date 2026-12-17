parts = [
    "Perfect Iced Matcha Latte, in grams",
    "4 g ceremonial matcha, 50 g water, 170 g cold milk, 10 g honey, 120 g ice.",
    "Sift matcha into a bowl; lumps are bitter.",
    "Add water at 75°C and whisk in a brisk W for 20 seconds, until glossy foam forms.",
    "Tip: never boiling — hotter scorches it harsh; just 50 g stays bold through milk and ice.",
    "Dissolve the honey in the warm matcha.",
    "Ice, then milk, in a tall glass; trickle matcha over a spoon to float green on white.",
    "Stir once; drink cold, layers swirling.",
]
entry = "\n".join(parts)
print(entry)
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(entry + "\n")
except OSError:
    pass
