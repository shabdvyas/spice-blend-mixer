#!/usr/bin/env python3
"""Spice Blend Mixer - mix classic spice blends in any batch size."""
import argparse

BLENDS = {
    "garam masala": {"Cumin": 2, "Coriander": 2, "Cardamom": 1, "Cinnamon": 1,
                     "Black pepper": 1, "Cloves": 0.5, "Nutmeg": 0.5},
    "italian herbs": {"Oregano": 2, "Basil": 2, "Thyme": 1, "Rosemary": 1,
                      "Garlic powder": 1, "Red chilli flakes": 0.5},
    "taco seasoning": {"Chilli powder": 2, "Cumin": 1.5, "Paprika": 1, "Garlic powder": 1,
                       "Onion powder": 1, "Oregano": 0.5, "Salt": 1},
    "pumpkin spice": {"Cinnamon": 3, "Ginger": 1, "Nutmeg": 1, "Allspice": 0.5, "Cloves": 0.5},
}


def mix(name, total_grams):
    key = name.strip().lower()
    if key not in BLENDS:
        return f"Unknown blend '{name}'. Available: {', '.join(sorted(BLENDS))}."
    blend = BLENDS[key]
    total_parts = sum(blend.values())
    lines = [f"\n{name.title()} - {total_grams}g batch:"]
    for spice, parts in blend.items():
        grams = total_grams * parts / total_parts
        lines.append(f"  - {spice}: {grams:.1f} g ({parts} parts)")
    lines.append("\nMix well and store in an airtight jar away from light.")
    return "\n".join(lines)


def demo():
    print(mix("garam masala", 40))
    print(mix("taco seasoning", 30))


def main():
    ap = argparse.ArgumentParser(description="Mix a spice blend in any batch size.")
    ap.add_argument("blend", nargs="?", help="Blend name")
    ap.add_argument("grams", nargs="?", type=float, help="Total batch size in grams")
    ap.add_argument("--demo", action="store_true", help="Show demo blends")
    ap.add_argument("--list", action="store_true", help="List available blends")
    args = ap.parse_args()
    if args.demo:
        demo()
        return
    if args.list or (not args.blend and not args.grams):
        print("Available blends:")
        for name, blend in sorted(BLENDS.items()):
            print(f"  - {name.title()}: {', '.join(blend)}")
        return
    if args.blend and args.grams:
        print(mix(args.blend, args.grams))
        return
    print("Usage: python3 spice_blend_mixer.py 'garam masala' 40")


if __name__ == "__main__":
    main()
