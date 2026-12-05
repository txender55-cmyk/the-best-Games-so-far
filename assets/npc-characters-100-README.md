# Close Top-Down NPC Pack — Reworked

This replaces the previous NPC atlas with a more deliberate 100-character set. Each character has its own palette, a selected body/clothing construction, a hairstyle or headwear silhouette, and a profession-flavored prop. The library has 10 body constructions, 10 head silhouettes, and 10 prop designs, combined and palette-tuned per NPC. The characters are independently addressable; they are not 100 animation frames.

## Files

- `npc-characters-100.svg` — transparent 480 × 640 atlas, 10 columns × 10 rows, each cell 48 × 64 pixels. Includes all vector artwork and labeled NPC symbols.
- `npc-characters-100.json` — sprite IDs, positions, archetypes, body style and prop metadata.

## Slicing

For `npc001`, crop x=0, y=0, width=48, height=64. Each column advances x by 48 pixels; each row advances y by 64 pixels. Coordinates use a top-left origin. Export the SVG to transparent PNG if your engine needs raster images, and use nearest-neighbor filtering when scaling to preserve the crisp edges.

This is artwork and metadata only—not movement, dialogue, AI, or animation. The SVG uses reusable vector components but has 100 separately styled NPC designs. It is suitable as a base art pack; for a final production game, review the sprites at actual in-game scale and refine any style mismatches.
