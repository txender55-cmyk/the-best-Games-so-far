# Close Top-Down World Sprite Pack

An original 64-sprite pack for building out a cozy open-world game. The art is designed from a close overhead viewpoint with crisp, blocky pixels, transparent backgrounds on object sprites, and a shared palette.

## Files

- `topdown-world-sprites.svg` — an 8 × 8 atlas, 384 × 384 pixels in its viewBox. Each cell is a 48 × 48 sprite. The SVG contains reusable named symbols as well as a laid-out sheet.
- `topdown-world-sprites.json` — sprite IDs, categories, and top-left atlas coordinates for slicing the sheet.

## What's inside

8 terrain tiles; 8 nature sprites; 8 resource/harvest sprites; 8 outdoor props; 8 buildings; 8 interior objects; 8 tools and pickups; and 8 food/vehicle sprites. Includes grass, paths, water, trees, rocks, crops, fences, lights, houses, a shop, barn, greenhouse, furniture, tools, collectible items, cars, a bicycle, and a boat.

## Using the atlas

The SVG is artwork, not game logic. It can be opened as an image or imported into an editor. To render a single sprite from the atlas, crop the cell at its manifest `x`,`y` coordinate with a 48 × 48 size. For game engines that require PNG, export the SVG atlas to PNG with transparency and use nearest-neighbor filtering when scaling it. Keep the 48 × 48 cells unfiltered to preserve the crisp pixel look.

The named `<g id="...">` artwork groups can also be reused from SVG-aware tools. This pack has no external image, font, or runtime dependencies.
