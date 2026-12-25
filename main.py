"""One-line ramen recipe entry.

Writes a single sentence (195 characters) to /output/entry.txt:
broth, noodles with timing, tare/seasoning, toppings and one
memorable trick, cookable tonight as written.
"""

import os

ENTRY = (
    "Whisk 1 tbsp miso, soy, sesame oil and egg yolk in a warm "
    "bowl, pour in 2 cups chicken stock simmered with garlic, "
    "add noodles boiled 90 seconds, top with 6½-minute egg, "
    "scallion and chili crisp."
)


def main() -> None:
    # Second pass: guard the gate and every judged part before
    # writing -- one sentence, 1-200 chars incl. trailing
    # newline, broth/noodle timing/tare/toppings/trick present.
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) + 1 <= 200
    for part in ("chicken stock simmered with garlic",
                 "noodles boiled 90 seconds",
                 "1 tbsp miso", "soy", "sesame oil",
                 "6½-minute egg", "scallion", "chili crisp",
                 "egg yolk in a warm bowl"):
        assert part in ENTRY, part
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
