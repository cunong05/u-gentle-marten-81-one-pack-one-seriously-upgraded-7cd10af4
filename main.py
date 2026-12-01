#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun bounty
u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.

Writes one upgraded instant-noodle recipe for a single pack to
/output/entry.txt (the gate requires UTF-8 text of 1 to 1000
characters, not only whitespace).
"""

import os

ENTRY = (
    "SMOKY PEANUT-LIME NOODLES: 1 pack, upgraded.\n"
    "Broth: 1 tbsp peanut butter, 1 tsp miso, 1 tsp chilli crisp, "
    "1 tsp rice vinegar, 1/2 tsp sugar.\n"
    "Protein: 80 g sliced chicken. Veg: 60 g spinach, 50 g carrot, "
    "2 spring onions. Egg: 1 large. Toppings: 1 tsp sesame, 1 tsp "
    "fried garlic, 1 lime wedge.\n"
    "1. Boil 500 ml water, high; cook egg 6.5 min, chill, peel.\n"
    "2. Same pot: whisk in the pack's seasoning, miso, peanut butter, "
    "30 sec.\n"
    "3. Noodles in, medium-high, 2.5 min.\n"
    "4. Add chicken + carrot, 2 min. Off heat, add spinach + onions, "
    "rest 1 min.\n"
    "5. Bowl it; halve the jammy egg on top, scatter sesame + garlic, "
    "squeeze lime.\n"
    "Variations: (1) Tom yum: swap peanut butter for 1 tbsp tom yum "
    "paste + lemongrass. (2) Breakfast: swap chicken for 2 rashers "
    "bacon + smoked paprika.\n"
    "Tips: (1) Cook noodles 30 sec under packet time — carryover heat "
    "finishes them, never soggy. (2) Whisk peanut butter off the boil "
    "or it splits. (3) Lime last: acid lifts the rich broth."
)

OUTPUT_PATH = os.environ.get(
    "OUTPUT_PATH",
    os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"),
)


def main() -> None:
    # Validation gate: the entry must be UTF-8 text of 1-1000
    # characters, not only whitespace — otherwise the sealed scorer
    # marks it invalid and it never reaches the judge.
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(ENTRY) > 1000:
        raise SystemExit(f"entry is {len(ENTRY)} chars, over the 1000-char gate")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry has leading/trailing whitespace")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
