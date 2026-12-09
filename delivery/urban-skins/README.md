# WO-C12-012 urban skin handoff

CLAIMED BY: Kimi urban-skin worker
STARTED: 2026-11-30
FILES: `renders/kolmogorov/urban-expansion/**`, `out/textures/kolmogorov/urban-expansion/**`, and `delivery/urban-skins/**`. The former one-shot generator and its tests live outside CubicWave in KolmoTextureGenerator's ignored local legacy storage.

## Result

Three coordinated packs contain all 21 requested surface materials. Each material has fresh, weathered, and derelict variants, for 63 source images and 63 final RGB PNG tiles. Every tile is 512 x 512 pixels, covers 1 m per UV repeat at 512 px/m, and declares `nearest` sampling with `REPEAT` wrapping.

The packs are:

- `rust-long-drive`: clapboard, plywood, corrugated steel, fieldstone, stucco, asphalt, and diner enamel.
- `urban-hotel-tower`: precast, brick, aluminum, glazing, lobby tile, hotel wood, and chain-hotel accent colors.
- `cold-marine-civic`: ice blocks, snow, dock timber, galvanized steel, bridge concrete, bleacher aluminum, and court paint.

All surfaces are procedural. Real LoRA generation did not occur. The CLI and architecture weight were present, but the base checkpoint, Qwen text encoder, and VAE were missing. Source receipts and texture manifests record `generation_method: procedural`, `lora_generation: false`, the missing components, deterministic seeds, source/output hashes, and sampling contracts.

No doors, windows, mullions, railings, stairs, openings, text, or logos are baked into the materials. Those features remain geometry-authored.

## Receipts

- `manifest.json`: pack index, provenance status, visual receipts, and validation summary.
- `compatibility-matrix.json` and `compatibility-matrix.csv`: 18 material-binding variants across shack, house, shop, warehouse, hotel, and bridge families.
- `bindings/`: new material-only IDs and JSON files. These reference existing GLBs without exporting or modifying geometry.
- `material-only-gate.json`: source GLB SHA-256, actual POSITION accessor byte hashes, computed bounds, and socket preservation checks.
- `swatch-contact-sheet.png` and `swatches/`: all material and wear/color variants.
- `seams/`: 21 nearest-sampled 3 x 3 repeat renders using the weathered variants.
- `validation.json`: dimensions and exact opposite-edge checks for all 63 final tiles.
- `test-results.txt`: focused urban-skin tests plus the existing Kolmogorov regression tests.

The texture and geometry gates do not claim a 40 m scene-camera validation. The supplied swatches and seam sheets are material proofs, not replacements for an assembled-scene render.

## Historical verification

The delivered assets were verified on 2026-11-30: 16 tests ran and passed. The standalone tile check passed 63 textures with maximum opposite-edge channel delta 0. The material-only gate passed 18 bindings with zero generated GLBs and no source GLB modification. The one-shot generator was removed during the image-factory extraction; this section is a receipt, not a current command workflow.
