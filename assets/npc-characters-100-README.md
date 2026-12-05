# Close Top-Down NPC Character Pack (100)

A large original pack of **100 close top-down character sprites** for populating an open-world game. The sprites use a unified crisp-pixel style and shared proportions, with palette-varied clothes and skin, different hair colors, four body silhouettes, and a wide range of hats, work gear, glasses, packs, scarves, flowers, and other accessories.

## Files

- `npc-characters-100.svg` — transparent 480 × 640 atlas, arranged as 10 columns × 10 rows. Each cell is 48 × 64 pixels. SVG vector art with hard pixel edges; no external dependencies.
- `npc-characters-100.json` — sprite IDs, atlas coordinates, archetypes, outfit descriptions, accessories, and slicing metadata.

## Use in a game

For sprite `npc-001`, crop the atlas at `x: 0, y: 0`, size 48 × 64. Each next column advances x by 48; each row advances y by 64. Coordinates use a top-left origin. Export the atlas to transparent PNG if your engine does not accept SVG, then turn off smoothing/use nearest-neighbor filtering when scaling.

This is artwork and sprite metadata, not character animation or game logic. Several accessories can be layered to give NPCs distinctive silhouettes. Every character is a separate atlas cell and can be individually selected using the included manifest.
