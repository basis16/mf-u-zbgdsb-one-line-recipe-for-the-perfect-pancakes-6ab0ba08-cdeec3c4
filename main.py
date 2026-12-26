"""One-line recipe for the perfect pancakes (make.fun program/v1 entry).

Writes a single sentence, at most 200 characters, to /output/entry.txt.
Pure standard library; no input, no network.
"""

import os

# Exactly 200 characters: ratio, double leavening, rest, heat and the
# bubble cue, with the whipped white folded in after the rest so its
# air is not lost while the batter sits.
LINE = (
    "Stir 200g flour into 250ml buttermilk with 2 tsp baking powder, "
    "1/2 tsp soda, salt and 1 yolk until lumpy, rest 10 min, fold in "
    "whipped white, fry in butter on medium heat till bubbles pop, flip once."
)


def main(output_path: str = "/output/entry.txt") -> None:
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
