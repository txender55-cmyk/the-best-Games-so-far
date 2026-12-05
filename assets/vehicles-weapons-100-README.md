# Close Top-Down Vehicles & Weapons Pack

An original 100-slot SVG asset atlas for the open-world game: **50 vehicles and 50 weapons**. Each cell is 64 × 64 with transparent background and crisp edges. Includes bikes, scooters, cars, vans, trucks, buses, off-road rigs, hovercars, speeders, and rovers, plus swords, daggers, spears, bows, staves, pistols, rifles, shotguns, launchers, and energy blades.

## Files

- `vehicles-weapons-100.svg` — all artwork in a 640 × 640, 10-column × 10-row atlas.
- `vehicles-weapons-100.json` — IDs, grid coordinates, families, and variant numbers.

## Honest asset notes

There are 10 distinct vehicle silhouettes and 10 distinct weapon silhouettes, each presented in five palette treatments (50 slots per category). This gives a broad usable set with color variety; it is **not** 100 completely different silhouettes. The sprites are SVG shape-based artwork with hard edges, not PNG files, animation frames, or game logic. Export to transparent PNG and use nearest-neighbor filtering for a pixel-art workflow.

## Atlas layout

Rows 0–4 are vehicles; rows 5–9 are weapons. Each row has 10 columns. Cell coordinate is `(column × 64, row × 64)` from the top left. For example, `vehicle-001` is at (0,0), and `weapon-001` is at (0,320).
