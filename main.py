"""One-line recipe for the perfect pancakes (make.fun program/v1 entry).

Writes a single sentence, at most 200 characters, to /output/entry.txt.
Pure standard library; no input, no network.
"""

import os

# Exactly 200 characters: ratio, double leavening, measured salt and
# sugar, rest, heat, the bubble cue and a timed second side, with the
# whipped white folded in after the rest so its air is not lost while
# the batter sits.
LINE = (
    "Mix 200g flour, 2 tsp baking powder, 1/2 tsp soda, 3g salt, "
    "12g sugar, 250ml buttermilk + 1 yolk till lumpy; rest 10min, "
    "fold in whipped white, butter-fry on medium heat till bubbles "
    "pop, flip, 1 min."
)


def main(output_path: str = "/output/entry.txt") -> None:
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
