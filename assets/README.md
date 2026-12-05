# Pixel Harbor City Pack

Original, self-contained pixel-art assets for a large city map. Everything is drawn with SVG shapes; there are no external images, fonts, or runtime dependencies.

## Included

- `city-atlas.svg` — an atlas of 24 original 96 × 88 tile illustrations: terrain, water, streets, highway, bridge, parks, residential and industrial buildings, civic services, and rail.
- `large-city-map.svg` — a large 1600 × 1000 sample map combining a downtown core, neighborhoods, harbor, container port, airport, rail, highways, civic buildings, and green space.

## Use

Open either SVG directly in a browser or import it into a vector editor. The atlas tiles are vector symbols, so they stay crisp when scaled. For a pixel-game look, use nearest-neighbor sampling if rasterizing and keep `shape-rendering="crispEdges"` enabled. The sample map is a composed scene; the atlas is the reusable asset sheet.

## Palette

The pack uses a compact, coordinated palette: deep navy outlines, cool slate streets, teal water, layered greens, warm sand/brick roofs, and bright civic accent colors. All artwork is original to this repository.
