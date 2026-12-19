"""Midnight Pantry Rescue recipe card entry.

Writes the recipe card to /output/entry.txt, where the make.fun
gate reads it. The same card ships in the repo as entry.txt.
"""

import os

CARD = """3 A.M. CRISP-EDGE TUNA RICE (1 pan, 8 minutes)

INGREDIENTS
- 200 g cold leftover rice
- 95 g canned tuna in oil, drained; keep 1 tbsp oil
- 1 egg; 2 tbsp frozen peas or sweetcorn
- 2 tbsp chili crisp or sambal
- 1 tbsp sweet soy; 1 tsp soy; 1 tsp lime juice
- Spring onion, if you have it

METHOD
1. Heat tuna oil in a non-stick pan, medium-high, 30 seconds.
2. Add rice and peas. Spread flat; leave 2 minutes untouched
   for crisp, golden edges. Stir once.
3. Push rice aside. Crack in the egg; scramble 30 seconds,
   then fold through.
4. Add tuna in big flakes, chili crisp and both soys. Toss
   1 minute until glossy. Off heat, add lime.
5. Eat from the pan, spring onion snipped over.

PRO TIP: Cold rice crisps; fresh rice steams. Spread fresh
rice on a plate 5 minutes first, and never stir the crust away.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
