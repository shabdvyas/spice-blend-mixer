# Spice Blend Mixer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Mix classic spice blends in any batch size, by weight.

## Features

- 4 classic blends: garam masala, Italian herbs, taco seasoning, pumpkin spice
- Ratio-based mixing scaled to any total weight in grams
- Per-spice gram amounts with part counts
- Storage tip included with every blend

## How to Run

```bash
python3 spice_blend_mixer.py --demo
```

No extra packages needed — Python standard library only. Run `python3 spice_blend_mixer.py --help` to see all options.

## Example Output

```
$ python3 spice_blend_mixer.py "garam masala" 40

Garam Masala - 40g batch:
  - Cumin: 10.0 g (2 parts)
  - Coriander: 10.0 g (2 parts)
  - Cardamom: 5.0 g (1 parts)
  - Cinnamon: 5.0 g (1 parts)
  - Black pepper: 5.0 g (1 parts)
  - Cloves: 2.5 g (0.5 parts)
  - Nutmeg: 2.5 g (0.5 parts)

Mix well and store in an airtight jar away from light.
```

## Author

**Shabd Vyas** — Junior AI Engineer
- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
