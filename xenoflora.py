#!/usr/bin/env python3
"""Xenoflora: a field guide to plants that don't exist.

Give it a seed, get back a species: a binomial name, a habitat, a
description, and a small ASCII sketch. Same seed, same plant, always —
not because anyone needs that, but because a species that changed
every time you looked it up wouldn't be a species.
"""
import argparse
import random
import sys

GENUS_HEAD = ["Xan", "Myro", "Pel", "Oro", "Ith", "Cael", "Vulp", "Ser",
              "Anth", "Krys", "Mol", "Thal", "Vesp", "Nyx", "Pyro", "Glau"]
GENUS_TAIL = ["odendron", "ophyllum", "anthus", "ia", "ella", "opsis",
              "urus", "ites", "ara", "idium", "onia", "astrum"]
SPECIES_EPITHET = ["nocturnalis", "pallida", "spinifera", "gracilis",
                   "umbrosa", "ferruginea", "mutabilis", "lacrimans",
                   "reticulata", "inversa", "silentis", "candescens",
                   "obliqua", "hibernalis", "errantis", "vitrea"]

HABITATS = [
    "crevices of thermal vents, where the rock stays warm past midnight",
    "the underside of floodplain stones, upstream of old bridges",
    "salt flats, in the brief weeks after the rare rain",
    "the canopy gap left by a fallen elder tree",
    "roadside ditches that nobody has mowed in a decade",
    "the thin soil between railway ties",
    "limestone sinkholes, rooted sideways into the dark",
    "dune slacks, just above the reach of the highest tide",
    "abandoned terraces, in the cracks of old retaining walls",
    "the margins of glacial lakes, where the ice retreated last",
]

LEAF_SHAPES = ["lance-shaped", "deeply lobed", "needle-thin", "fan-pleated",
               "heart-shaped", "serrated", "whorled in threes", "scale-like",
               "trumpet-curled", "absent — photosynthesis occurs in the bark"]

FLOWER_TRAITS = [
    "opens only in fog", "closes if touched, reopens after an hour",
    "smells faintly of wet stone", "has no scent detectable to humans",
    "turns to face the nearest source of moving water",
    "blooms for a single night each year", "is pollinated by moths that die within it",
    "produces no nectar, and no one has worked out why it is visited anyway",
    "changes color as it ages, pale to rust",
    "is self-sterile — it needs a second, unrelated plant nearby to seed at all",
]

QUIRKS = [
    "Seedlings fail unless a specific lichen is already present in the soil.",
    "The root system is wider than the visible plant by a factor of six or more.",
    "It is eaten by exactly one known insect, and nothing else touches it.",
    "Older specimens hollow out from the center while the outer ring keeps growing.",
    "It survives fire by dying back completely and regrowing from an unburnt node underground.",
    "No cultivated specimen has ever flowered; it only blooms in its original habitat.",
    "The plant is mildly toxic to livestock and entirely harmless to humans, or the reverse — accounts disagree.",
    "It appears to compete with nothing; nothing else grows where it grows, and nothing explains why.",
]


def species(seed):
    rng = random.Random(seed)
    genus = rng.choice(GENUS_HEAD) + rng.choice(GENUS_TAIL)
    epithet = rng.choice(SPECIES_EPITHET)
    habitat = rng.choice(HABITATS)
    leaf = rng.choice(LEAF_SHAPES)
    flower = rng.choice(FLOWER_TRAITS)
    quirk = rng.choice(QUIRKS)
    height_cm = rng.randint(4, 420)
    stem_segments = max(1, min(9, height_cm // 50 + rng.randint(0, 2)))
    branch_chance = rng.random()
    leaf_symbol = rng.choice(["*", "o", "^", "v", "#", "+"])
    flower_symbol = rng.choice(["@", "%", "&", "8"]) if rng.random() > 0.15 else None
    return {
        "name": f"{genus} {epithet}",
        "habitat": habitat,
        "height_cm": height_cm,
        "leaf": leaf,
        "flower": flower,
        "quirk": quirk,
        "stem_segments": stem_segments,
        "branch_chance": branch_chance,
        "leaf_symbol": leaf_symbol,
        "flower_symbol": flower_symbol,
        "seed": seed,
    }


def sketch(sp, rng):
    rows = []
    width = 15
    mid = width // 2
    for level in range(sp["stem_segments"], 0, -1):
        row = [" "] * width
        row[mid] = "|"
        if rng.random() < sp["branch_chance"]:
            spread = rng.randint(1, min(4, mid))
            for offset in range(1, spread + 1):
                if rng.random() < 0.7:
                    row[max(0, mid - offset)] = sp["leaf_symbol"]
                if rng.random() < 0.7:
                    row[min(width - 1, mid + offset)] = sp["leaf_symbol"]
        rows.append("".join(row))
    top = [" "] * width
    if sp["flower_symbol"]:
        top[mid] = sp["flower_symbol"]
        if rng.random() < 0.5:
            top[mid - 1] = sp["leaf_symbol"]
            top[mid + 1] = sp["leaf_symbol"]
    else:
        top[mid] = sp["leaf_symbol"]
    rows = [("".join(top))] + rows
    rows.append(" " * mid + "=" * 1)
    return "\n".join(rows)


def entry(seed):
    sp = species(seed)
    rng = random.Random(seed)  # separate stream, so sketch layout is stable per seed too
    rng.random()  # burn one draw so the sketch isn't identical in shape to the trait rolls
    lines = [
        f"{sp['name']}",
        f"  seed: {sp['seed']}",
        f"  height: ~{sp['height_cm']} cm",
        f"  habitat: {sp['habitat']}",
        f"  leaves: {sp['leaf']}",
        f"  flower: {sp['flower']}" if sp["flower_symbol"] else "  flower: none observed",
        f"  note: {sp['quirk']}",
        "",
        sketch(sp, rng),
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seed", nargs="?", default=None,
                         help="Any string or number. Omit for a random one (printed, so you can look the plant up again).")
    parser.add_argument("-n", "--count", type=int, default=1, help="How many species to generate.")
    args = parser.parse_args()
    base = args.seed if args.seed is not None else str(random.randrange(10**9))
    for i in range(args.count):
        s = base if args.count == 1 else f"{base}:{i}"
        print(entry(s))
        if i < args.count - 1:
            print()
    if args.seed is None:
        print(f"\n(seed was {base} — run `xenoflora.py {base}` to find this one again)", file=sys.stderr)


if __name__ == "__main__":
    main()
