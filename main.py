#!/usr/bin/env python3
"""One Perfect Dish: Soto Ayam Lamongan.

Writes one concrete Indonesian recipe to /output/entry.txt.
Stdlib only. No network, no input files.
"""

import os

RECIPE = """SOTO AYAM LAMONGAN — serves 4, 50 min

Golden turmeric broth, shredded chicken, crunchy koya — Lamongan's breakfast bowl.

BROTH: 1 chicken (1.2 kg), quartered; 2 L water; 4 lemongrass, bruised; 5 kaffir lime leaves; 3 cm galangal.
PASTE, blended: 8 shallots, 5 garlic, 4 candlenuts, 3 cm turmeric, 2 cm ginger, 1 tsp coriander, 1/2 tsp white pepper.

1. Simmer chicken with lemongrass, lime leaves, galangal, medium heat, 25 min, until meat pulls off the bone. Lift out, shred.
2. Fry paste in 2 tbsp oil, medium heat, 5 min, until fragrant and golden at the edges. Stir in; add 1 1/2 tsp salt, 1 tsp sugar.
3. Soak 200 g vermicelli in hot water 3 min; drain. Halve 3 boiled eggs.
4. Bowl: vermicelli, bean sprouts, chicken, egg. Ladle over steaming broth; top with spring onion, celery, fried shallots, lime.

Koya is the trick: grind 100 g prawn crackers with 5 fried garlic cloves; sprinkle 1 tbsp per bowl at the table. Never boil it in — broth clouds, crunch dies.
"""


def main() -> None:
    # The gate scores only UTF-8 text of 1 to 1000 characters.
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(f"recipe is {len(RECIPE)} chars, outside the 1-1000 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
