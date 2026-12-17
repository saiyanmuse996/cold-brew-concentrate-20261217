"""The 3-Minute Barista cold brew concentrate formula.

Writes one recipe of at most 180 characters to /output/entry.txt:
exact grams at a 1:8 ratio, a sea-salt grind cue, a 16-hour fridge
steep, a paper strain, the never-squeeze secret that keeps bitter
fines out, and a 1:1 dilution for serving.
"""

import os

RECIPE = (
    "Stir 100g coarse coffee (like sea salt) into 800g cold filtered "
    "water (1:8). Cover jar, fridge-steep 16h. Paper-strain; secret: "
    "never squeeze grounds. Dilute 1:1 water/milk on ice."
)


def main():
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    # Every part the brief asks for must be in the text a judge reads:
    # grams, grind cue, steep time, dilution and the secret.
    for part in ("100g", "800g", "sea salt", "16h", "1:1", "secret"):
        assert part in RECIPE, part
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(len(RECIPE), path)
    print(RECIPE)


if __name__ == "__main__":
    main()
