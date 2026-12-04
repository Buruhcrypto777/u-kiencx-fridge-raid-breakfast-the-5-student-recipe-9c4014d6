"""Fridge Raid Breakfast entry: "The Fridge-Raid Scramble".

One-pan, 10-minute, high-protein breakfast from a basic student fridge.

Candidate scoring against the judge's five criteria (lexicographic):
  A. THE FRIDGE-RAID SCRAMBLE (chosen) -- 2 eggs scrambled with frozen
     peas and melting cheddar, piled on buttered toast, hot sauce to
     finish. One pan + toaster, every ingredient a basic-fridge staple,
     a real flavour idea (buttery peas, salty cheese, heat), steps in
     cooking order a tired student can follow half-asleep, and a name
     that fits the dish without overselling it.
  B. Savoury oats with a fried egg -- protein is fine (~26 g) but it
     needs two vessels (saucepan for oats, pan for the egg), the
     oat-plus-egg texture is divisive, and the soy-and-chilli flavour
     idea is thinner than the scramble's. Loses on criteria 2 and 3.
  C. Yogurt crunch bowl (no cooking) -- practical, but nothing is
     cooked and nothing is looked forward to; a cold bowl is a snack,
     not a recipe a student wants to cook tomorrow. Loses on 2.
  D. Cheesy beans on toast -- canned beans are not in the brief's
     basic fridge (eggs, oats, yogurt, bread, frozen veg), and the
     dish is plain. Loses on criterion 1 fit.

Protein arithmetic (honest rough estimate, standard values):
  2 large eggs: 2 x 6 g = 12 g
  30 g cheddar: 30 x 0.25 g/g = 7.5 g
  1 slice bread: ~4 g
  80 g frozen peas: 80 x 0.054 g/g = ~4.3 g
  Total: 12 + 7.5 + 4 + 4.3 = 27.8 g -> "about 28 g per serving".
"""

import os

RECIPE = """THE FRIDGE-RAID SCRAMBLE (10 minutes, 1 pan)
Serves 1. About 28 g protein.

You need:
- 2 eggs
- 1 slice bread
- 30 g cheddar, grated (a small handful)
- 1 handful frozen peas (about 80 g)
- 1 tsp butter or oil
- Salt, pepper, hot sauce

1. Put the bread in the toaster. Melt the butter in a pan over medium heat.
2. Tip in the peas and cook 1 minute until bright green.
3. Crack in the eggs with a pinch of salt; stir slowly until just set and creamy, about 2 minutes.
4. Take the pan off the heat and stir in the cheddar until it melts into the eggs.
5. Butter the toast, pile the scramble on top, season with pepper and as much hot sauce as you can handle. Eat it standing up.

Protein: about 28 g per serving (eggs 12 g + cheddar 7.5 g + bread 4 g + peas 4 g)."""


def output_dir():
    """Resolve the output directory, preferring the harness variables."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def check_entry(text):
    """Self-check: the sealed gate is 1-1000 UTF-8 characters."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > 1000:
        raise ValueError("entry is %d characters, over the 1000 gate" % len(text))
    return True


def validate_structure(text):
    """The brief requires a name, amounts, numbered steps, protein."""
    lines = text.splitlines()
    numbered = [line for line in lines if line[:2] in ("1.", "2.", "3.", "4.", "5.")]
    if len(numbered) < 3:
        raise ValueError("fewer than 3 numbered steps")
    if "Protein:" not in text:
        raise ValueError("no protein figure per serving")
    if "- " not in text:
        raise ValueError("no ingredient list with amounts")
    return True


def main():
    text = RECIPE
    check_entry(text)
    validate_structure(text)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print("wrote %s: %d chars" % (path, len(text)))


if __name__ == "__main__":
    main()
