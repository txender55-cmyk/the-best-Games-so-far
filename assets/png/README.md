# Pixel-art PNG export and grounded character animation

The SVG atlases in this repo are convenient source illustrations, but converting them to PNG does not add animation, improve their detail, or fix contact with the ground. This generator creates a separate raster character pack designed around those issues.

## Generate PNG animation sheets

From the repository root:

```bash
python -m pip install -r requirements-art.txt
python tools/generate_pixel_art.py
```

This produces 100 transparent PNG sprite sheets under `assets/png/npcs/`. Each character has four directions (south, west, east, north) and four walk frames per direction. Each frame is drawn at 48×64 native pixels and enlarged 4× with nearest-neighbor scaling (192×256 per frame); each sheet is 768×1024. The JSON manifest lists the frame grid, direction order, role, and contact point.

The character art includes foot shadows, a consistent baseline/contact point, alternating legs, counter-swinging arms, surface-level footwear, palettes, head silhouettes, outfit trim, and role props. It is an original stylized procedural pack, not hand-painted 100 bespoke production characters. Inspect it in-engine at the intended scale and tune the script's palette/style tables to your project's art direction.

## Why a generator instead of committed PNGs?

The GitHub file-writing interface available for this change can commit text source files, but cannot create or upload binary PNG blobs directly. Run the script locally to get actual PNGs. The script is deterministic and uses Pillow; no AI image service, model download, or external image assets are used.

For the previously committed SVG art, use your preferred SVG rasterizer/exporter to save PNGs with transparency and nearest-neighbor scaling. Rasterization only changes format; it does not turn the old illustrations into premium art or animated assets.
