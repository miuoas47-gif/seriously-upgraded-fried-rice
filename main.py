#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes a complete fried rice recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). No arguments, no network, deterministic, stdlib only.
"""

import os

RECIPE = """THE SERIOUSLY UPGRADED FRIED RICE
=================================
Serves 4 as a main course (about 6 cups) | 25 minutes, plus overnight rice

The upgrade: day-old jasmine rice, a screaming-hot wok, egg ribbons folded
in at the end, and a spoonful of XO sauce stirred through at the finish --
smoky, briny, deeply savoury, with real wok hei in every bite.

INGREDIENTS
-----------
Rice and eggs
  - 4 cups cooked jasmine rice, chilled overnight (about 600 g)
  - 3 large eggs, beaten with a pinch of salt
  - 2 tablespoons neutral oil, divided (peanut or rice bran)

The upgrade twist -- XO sauce
  - 2 tablespoons XO sauce (dried scallop and chilli, shop-bought or homemade)

Protein and vegetables
  - 200 g Chinese sausage (lap cheong), diced small
  - 150 g raw prawns, peeled, deveined, halved lengthways
  - 1 cup frozen peas, thawed
  - 3 spring onions, thinly sliced, whites and greens kept separate
  - 2 cloves garlic, finely minced
  - 1 tablespoon fresh ginger, finely grated
  - 1 small carrot, diced into 5 mm cubes

Sauce (mixed together in a small bowl)
  - 2 tablespoons light soy sauce
  - 1 tablespoon dark soy sauce (for colour)
  - 1 tablespoon Shaoxing wine
  - 1 teaspoon sesame oil
  - 1 teaspoon sugar
  - 1/2 teaspoon white pepper

To finish
  - 1 teaspoon chilli crisp, plus more to serve
  - 1 tablespoon toasted sesame seeds
  - 2 tablespoons crispy fried shallots (shop-bought is fine)
  - Extra spring onion greens and a lime wedge, to serve

METHOD
------
1. Prep the rice. Break up the cold rice with wet hands until every grain
   is separate. Cold, dry rice fries; warm, clumped rice steams into mush.
2. Mix the sauce. Combine the light and dark soy, Shaoxing wine, sesame
   oil, sugar and white pepper in a small bowl. Keep it by the stove.
3. Fry the egg ribbons. Heat 1 tablespoon of oil in a wok over high heat
   until it shimmers. Pour in the beaten eggs, let them set for 10 seconds,
   then drag a spatula through to make soft ribbons. Remove while still
   just glossy, about 30 seconds total. Set aside.
4. Sear the sausage and prawns. Add the remaining oil to the same wok.
   Fry the lap cheong for 1 minute until the edges crisp and the fat
   renders. Add the prawns and sear 1 minute per side until just pink.
   Remove both and set aside.
5. Bloom the aromatics. Lower the heat slightly, add the carrot, spring
   onion whites, garlic and ginger. Fry 45 seconds until fragrant -- do
   not let the garlic brown.
6. Get the wok screaming hot. Turn the heat to maximum and wait until a
   wisp of smoke rises from the wok. Add the rice and press it into the
   hot surface. Leave it untouched for 45 seconds so the grains toast and
   pick up wok hei, then toss and repeat twice more.
7. Sauce and toss. Pour the sauce around the edges of the wok (not on top
   of the rice) so it sizzles and caramelises. Toss hard for 1 minute
   until every grain is evenly amber.
8. Bring it together. Return the sausage, prawns and egg ribbons to the
   wok with the peas. Toss for 1 minute until heated through.
9. The upgrade finish. Take the wok off the heat, stir through the XO
   sauce and chilli crisp, then scatter the spring onion greens, sesame
   seeds and crispy shallots over the top. The shallots stay crunchy
   only if they go on last, off the heat. Serve immediately with lime
   wedges.

WOK TECHNIQUE NOTES
-------------------
- Day-old rice is non-negotiable: freshly cooked rice holds too much
  moisture and turns gluey. If you must cook it today, spread it on a
  tray and chill it uncovered for at least 2 hours.
- Never crowd the wok. If your wok is small, fry the rice in two batches
  so it sears instead of steaming.
- Let the rice sit undisturbed against the hot metal between tosses.
  That contact is where wok hei -- the smoky breath of the wok -- comes
  from. Constant stirring gives you steamed rice, not fried rice.
- Sauce around the edges, never poured on top: it hits the hot wok first,
  reduces instantly and coats the grains instead of pooling.

SERVING NOTE
------------
Serve straight from the wok into warm bowls, one generous mound per
person, with chilli crisp and lime on the table so everyone can tune
their own heat and brightness. It is a complete meal on its own; if you
want a side, a simple cucumber salad with rice vinegar is all it needs.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
