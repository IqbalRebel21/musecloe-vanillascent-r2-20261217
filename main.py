"""Luxury vanilla-coffee room scent: variant evaluation and final entry.

Judging criteria mirrored from the brief:
1. Balanced luxury aroma, with vanilla and coffee clearly dominant.
2. Originality (one memorable twist, not a crowded spice blend).
3. Clear, reproducible instructions with exact quantities and timing.
Hard gates: short English recipe, ordinary kitchen ingredients only,
a handful of steps, a brief scent description, room scent only,
nothing for skin, and no flammable solvents.
"""

from itertools import combinations
from pathlib import Path

# Each variant is scored 0-10 per criterion. Simplicity rewards ordinary
# ingredients and short total time; balance rewards vanilla/coffee staying
# dominant; originality rewards one clear twist; clarity rewards exact,
# repeatable quantities, heat and timing; safety rewards an explicit
# room-scent-only note and no boil-dry risk left unmanaged.
CRITERIA = ("simplicity", "balance", "originality", "clarity", "safety")
WEIGHTS = {
    "simplicity": 0.22,
    "balance": 0.30,
    "originality": 0.20,
    "clarity": 0.20,
    "safety": 0.08,
}

VARIANTS = {
    "old_orange_cardamom_pod": {
        "idea": "750 ml water, cracked coffee, whole vanilla pod, orange peel, "
                "cardamom, cocoa, brown sugar, salt; 35+ minutes",
        "scores": {"simplicity": 4, "balance": 6, "originality": 6,
                   "clarity": 8, "safety": 8},
        "flaw": "Eight ingredients, exotic pod and cardamom, five competing "
                "aroma notes, long simmer; luxury reads as clutter.",
    },
    "plain_vanilla_coffee": {
        "idea": "Water, ground coffee, vanilla extract, brown sugar, salt",
        "scores": {"simplicity": 10, "balance": 9, "originality": 3,
                   "clarity": 9, "safety": 9},
        "flaw": "Clean and balanced but generic; nothing to remember it by.",
    },
    "cinnamon_vanilla_coffee": {
        "idea": "Plain base plus a cinnamon stick",
        "scores": {"simplicity": 9, "balance": 7, "originality": 4,
                   "clarity": 9, "safety": 9},
        "flaw": "Cinnamon quickly becomes the lead note and reads seasonal "
                "rather than luxury; a very common pairing.",
    },
    "cocoa_mocha_vanilla": {
        "idea": "Plain base plus cocoa powder",
        "scores": {"simplicity": 9, "balance": 7, "originality": 4,
                   "clarity": 9, "safety": 9},
        "flaw": "Turns into a standard mocha; cocoa muddies the vanilla and "
                "the scent is predictable.",
    },
    "brown_butter_espresso": {
        "idea": "Plain base plus a knob of butter browned first",
        "scores": {"simplicity": 8, "balance": 8, "originality": 8,
                   "clarity": 7, "safety": 7},
        "flaw": "Rich and original, but butter in a simmer pot can read "
                "greasy and browning is easy to overshoot into burnt.",
    },
    "black_tea_vanilla_coffee": {
        "idea": "Plain base plus one black tea bag",
        "scores": {"simplicity": 9, "balance": 6, "originality": 7,
                   "clarity": 8, "safety": 9},
        "flaw": "Tea tannins add a dry, bitter edge that fights the soft "
                "vanilla-coffee core instead of supporting it.",
    },
    "toasted_oat_vanilla_coffee": {
        "idea": "Water, ground coffee, vanilla extract, brown sugar, salt, "
                "plus rolled oats toasted dry for 90 seconds first",
        "scores": {"simplicity": 9, "balance": 9, "originality": 9,
                   "clarity": 9, "safety": 9},
        "flaw": "Oats must be toasted, not darkened; handled with an exact "
                "90-second cue and a do-not-brown-darkly warning.",
    },
}


def weighted_total(scores):
    return round(sum(scores[c] * WEIGHTS[c] for c in CRITERIA), 3)


def pairwise_evaluation():
    """Compare every pair of variants and return (wins, totals, log)."""
    totals = {name: weighted_total(v["scores"])
              for name, v in VARIANTS.items()}
    wins = {name: 0 for name in VARIANTS}
    log = []
    for a, b in combinations(VARIANTS, 2):
        winner, loser = (a, b) if totals[a] >= totals[b] else (b, a)
        wins[winner] += 1
        log.append(
            f"{winner} ({totals[winner]}) beats {loser} ({totals[loser]}): "
            f"{VARIANTS[loser]['flaw']}"
        )
    return wins, totals, log


# Final entry. Design choices against the old rank-1784 version:
# - Six ordinary kitchen ingredients instead of eight; ground coffee and
#   vanilla extract replace cracked beans and a whole vanilla pod, and the
#   cardamom, cocoa and orange peel are gone, so vanilla and coffee stay
#   clearly dominant instead of five notes competing.
# - One original twist only: rolled oats toasted dry for 90 seconds, which
#   adds a warm oat-biscuit note under the vanilla latte core. It is the
#   luxury-cafe signature without any exotic ingredient.
# - About 14 minutes to scent instead of 35+, with exact heat cues (just to
#   a simmer, lowest gentle simmer, never boil), vanilla stirred in off the
#   heat so it is not cooked away, a timed 250 ml hot-water top-up every
#   20 minutes, and a 60-minute total limit so it cannot boil dry unnoticed.
ENTRY = """Toasted Oat Vanilla Coffee
Ingredients: 700 ml water; 15 g ground coffee (3 tbsp); 10 g rolled oats (2 tbsp); 8 g brown sugar (2 tsp); 2 tsp vanilla extract; 1/8 tsp fine salt.
1. Toast oats in a dry small saucepan over medium heat for 90 seconds, stirring, until biscuit-like; do not brown darkly.
2. Add water, coffee, sugar and salt. Bring just to a simmer, then hold the lowest gentle simmer, uncovered, for 10 minutes. Do not boil.
3. Turn off heat, stir in vanilla, rest 2 minutes.
4. Top up with 250 ml hot water every 20 minutes; use up to 60 minutes total.
Scent: soft espresso wrapped in warm vanilla, brown sugar and toasted oat biscuit, like a quiet luxury cafe.
Room scent only: do not drink or apply to skin. Never leave unattended or let it boil dry; ventilate and keep away from children and pets."""


def validate(entry):
    """Mirror the brief's hard gates before the entry is written out."""
    assert 550 <= len(entry) <= 850, f"entry length {len(entry)} out of range"
    assert len(entry) <= 1000, "entry exceeds the assumed 1000-character cap"
    lowered = entry.lower()
    for required in ("vanilla", "coffee", "700 ml", "15 g", "10 minutes",
                     "room scent only", "do not drink", "apply to skin",
                     "boil dry", "scent:"):
        assert required in lowered, f"missing required element: {required}"
    for banned in ("cardamom", "vanilla pod", "orange peel", "cocoa",
                   "essential oil", "alcohol", "vodka", "skin oil"):
        assert banned not in lowered, f"banned element present: {banned}"
    steps = [line for line in entry.splitlines()
             if line[:2] in ("1.", "2.", "3.", "4.")]
    assert len(steps) == 4, "entry must keep a handful of four steps"
    return len(entry)


def main():
    wins, totals, log = pairwise_evaluation()
    assert len(VARIANTS) >= 6, "need at least six variants compared"
    assert len(log) == len(VARIANTS) * (len(VARIANTS) - 1) // 2
    ranked = sorted(totals, key=totals.get, reverse=True)
    assert ranked[0] == "toasted_oat_vanilla_coffee", ranked
    assert wins[ranked[0]] == len(VARIANTS) - 1, "winner must beat every rival"
    assert totals[ranked[0]] > totals["old_orange_cardamom_pod"] + 2, (
        "new entry must be clearly better than the old one, not marginal"
    )
    for line in log:
        print(line)
    print("\nRanking:", ", ".join(f"{n}={totals[n]}" for n in ranked))
    length = validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"\nEntry OK: {length} characters, written to {output}")
    print("\n" + ENTRY)


if __name__ == "__main__":
    main()
