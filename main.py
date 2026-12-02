#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe (text only) to /output/entry.txt.
Deterministic: the same recipe bytes on every run.
"""

import os

RECIPE = """SMOKY GARLIC-CHILLI FRIED RICE — serves 2
Rice: 400g day-old jasmine rice, fridge-cold. Sauce: 2 tbsp light soy, 1 tbsp dark soy, 1 tsp fish sauce, 1 tsp sesame oil, 1/2 tsp sugar. Protein: 150g chicken thigh, diced. Veg: 100g peas, carrots, spring onion. Egg: 2, beaten. Aromatics: 4 garlic cloves, sliced; 1 tbsp ginger; 2 dried chillies.
1. Heat wok on high 2 min till smoking; add 2 tbsp oil.
2. Fry chicken 3 min till browned; set aside.
3. Garlic, ginger, chilli 30 sec till fragrant.
4. Egg in, scramble 30 sec; push aside.
5. Rice in; press flat and leave 30 sec to crisp, then toss 3 min on high. Sauce around the wok edge; toss 2 min.
6. Chicken back, veg in, toss 1 min. Rest 1 min off heat.
Serve at once with extra spring onion and chilli oil.
Variations: prawns instead of chicken (2 min); 1 tbsp gochujang for heat.
Tips: cold day-old rice stays separate; a smoking-hot wok gives smokiness; never crowd the wok or it steams and turns soggy."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE)} chars to {path}")

if __name__ == "__main__":
    main()
