#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe to entry.txt in
$MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

RECIPE = """MISO-BUTTER MUSHROOM RAMEN

One pack instant ramen, plus: 15g butter, 1 tbsp white miso, 100g mushrooms, 1 spring onion, 1 egg, 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp chilli, 500ml water.

1. Egg: boil 6.5 minutes on medium heat, ice water 2 minutes, peel, halve.
2. Melt butter on medium heat; fry mushrooms 3 minutes until browned, stir in miso and soy 30 seconds.
3. Add 500ml water and the seasoning sachet; boil on high heat.
4. Add noodles; cook 2 minutes 30 seconds on medium-high, stir once.
5. Off the heat, stir in sesame oil. Serve topped with mushrooms, egg, spring onion, chilli flakes.

Variations: (1) Use 100g chicken thigh instead of mushrooms, fried 4 minutes before the miso. (2) Spicy: 1 tsp gochujang with the miso, lime to finish.

Tips: (1) Brown the butter, toast the miso - rich broth, no extra salt. (2) A 6.5-minute egg gives a jammy yolk that enriches the broth. (3) Stop at 2.5 minutes - noodles finish in the hot broth, springy not soggy."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
