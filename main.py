"""Midnight pantry rescue recipe card, 600-950 characters.

Drafts considered:
1. Instant-noodle upgrade with egg and chili oil. Tasty, but every
   midnight cook already knows it; low rescue energy.
2. Canned-tuna rice bowl. Solid pantry logic, reads like lunch.
3. Peanut-butter sesame noodles from dry spaghetti. Five shelf-stable
   ingredients, exact ratios, sauce mixed in the serving bowl so
   there is one pan to wash at 1 a.m. Strong on every axis.
4. Tortilla pizza. Needs cheese in the fridge, not pure pantry.
5. Chickpea smash on crackers. No cooking, also no comfort.
6. Sweet version: mug cake from flour and cocoa. Dessert, not rescue.

Winner: draft 3. It assumes only dry goods plus a kettle, gives
gram-and-spoon ratios a sleepy person can follow, and the starchy
pasta water trick is a genuine pro move, not decoration.
"""

import os

CARD = """\
MIDNIGHT PANTRY RESCUE: PEANUT-SESAME NOODLES (1 serving, 10 min)

Pantry raid:
- Dry spaghetti or noodles: 90 g
- Peanut butter: 2 tbsp (32 g)
- Soy sauce: 1 tbsp (15 ml)
- Rice vinegar or lemon juice: 2 tsp (10 ml)
- Sugar or honey: 1 tsp (5 g)
- Chili flakes: 1/2 tsp; sesame oil: 1 tsp (5 ml) if you have it
- Optional: crushed peanuts, spring onion, frozen peas

Steps:
1. Boil noodles in salted water 8-9 min. Save 120 ml of the
   starchy cooking water before draining.
2. In your serving bowl, whisk peanut butter, soy sauce,
   vinegar, sugar, chili and sesame oil into a thick paste.
3. Whisk in 60 ml hot pasta water until glossy and pourable.
4. Add noodles; toss 30 seconds, splashing in more pasta
   water until every strand shines.
5. Top and taste: vinegar for brightness, chili for courage.

Pro tip: starchy water emulsifies peanut butter into a clinging
sauce, not a greasy puddle - if it seizes, a splash revives it.
"""


def _gate(text: str) -> None:
    body = text.strip()
    assert 600 <= len(body) <= 950, f"card is {len(body)} chars"
    assert "Pro tip:" in body and "90 g" in body
    assert body.count("\n") >= 10, "recipe card must stay multi-line"


def main() -> None:
    _gate(CARD)
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
