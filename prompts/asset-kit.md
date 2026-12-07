# Asset kit — build prompt

Hand this to whoever builds. It is a prompt, not a plan: it fixes method and numbers, and
brackets every value that is still open so the person holding the wheel decides them.

---

## 1. Target

Modular architectural assets for a low-poly-era game kit: walls, door frames, doors, panels.
Output is **glTF 2.0 binary (`.glb`)**, one file per piece, each piece usable standalone in a
scene and composable with the others on a fixed grid.

Art direction: Dreamcast / PS2 / PSX++ / N64++ render-era. Deliberate chosen faceted edges and crisp planar silhouettes readable at 3 m.

## 2. Method lock

- **Pure Python 3, standard library.** Build the vertex and index arrays directly in code, write the
  `.glb` container directly (JSON chunk + BIN chunk), embed textures as PNG `bufferView`s.
- **Pillow is dedicated to two tasks:** generating procedural textures, and rasterising preview PNGs
  directly from the shipped geometry.
- **Direct procedural code-to-glTF pipeline:** every vertex is emitted by code from **integer millimetre**
  inputs with exact unit scale and explicit mesh topology.
- Deterministic: same script, same bytes, every machine, pure reproducible output.

## 3. Coordinates (hard constants)

| property | value |
| --- | --- |
| units | 1 unit = 1 metre |
| up | **+Y** |
| facing | **+Z** points at the operator, screen-normal |
| origin | **Y = 0** is the floor plane; X = 0 is the module centre |
| allowed rotations | multiples of **90° about Y** |
| permitted scale | implicit unit scale `1.0` |

## 4. Lattice math — exact ring closure

Placement lives in **Z³ ⋊ C4**: integer millimetre translation, crossed with quarter turns about Y.
Composition of two placements is exact integer arithmetic plus an integer modulo 4. Consequences:

- Placements store integer translations and discrete quarter-turn indices directly.
- Wall rings close back onto the exact integer lattice by construction.
- Every piece sits as a clean root node with unit `[1, 1, 1]` scale and integer millimetre coordinates.
- SE(3) handles runtime camera and character motion; kit authoring lives purely in **Z³ ⋊ C4**.

When a piece features a 45° or 30° angle, author the angle directly in the mesh vertices facing +Z.

## 5. Module standards

- Largest unit: **3.000 m.** Every wall, frame and panel has at least one edge on 3.000 m.
- Grid field: **3.000 m cube** — each piece fits cleanly within its module bounds.
- **3.000 m equilateral triangle** panel is a first-class piece (height 2.598076 m).
- Wall thickness ladder:

| id | thickness | purpose |
| --- | --- | --- |
| `paper` | 0.004 m | placeholder shell: tile fast, replace later |
| `std` | 0.200 m | default solid wall |
| `var` | 0.100 – 0.300 m | rough masonry: castlegrade courses, boulder clusters |

- The thickness ladder must be **interchangeable in the same slot**: same footprint on X/Y, same
  origin, same UV density, only Z changes.
- Door openings, proposal — change freely: single **0.900 × 2.100 m**, double **1.800 × 2.100 m**,
  head height on a 0.100 m course line. `[TBD]`

## 6. UV and texture

- **1 UV unit = 1.000 m of surface.** UVs are world-planar projected per face, so two adjacent
  pieces align seamlessly across shared edges. This is the whole reason for the fixed density.
- Standard set: **512 × 512 px per 1 m tile**, `wrapS/T = REPEAT`, mipmapped edge-to-edge.
- Placeholder look: graph paper, 0.250 m minor lines, 1.000 m major lines, warm paper base,
  registration ticks in the corners. It should read "I am a template, replace me" and still look
  deliberate on screen.
- Kolmogorov set: generate material studies locally with `tools/kolmogorov_generate.py` and the paid architecture LoRA, then finish them with `tools/kolmogorov_texture.py`. Standard tiles are 512 × 512 px per 1 m; HD variants are 1024 × 1024 px at the same UV density. Use nearest sampling and `REPEAT` wrapping, preserve generation receipts in `out/textures/kolmogorov/manifest.json`, and swap materials without changing geometry.

## 7. Build order

1. Paper-thin placeholder: 3×3×0.004 m panel, plus the 3.000 m triangle. **Done.**
2. Standard wall: 3×3×0.200 m. **Done.**
3. Thickness variation 0.100 – 0.300 m: cobble boulders, castle courses. Each variant keeps the
   3.000 m footprint and swaps Z.
4. Wall frame + door openings: single and double, frame reusable by both.
5. Door leaves: single and double, thickness matched to the frame reveal.
6. HD texture set and any 1024+ material swaps.
7. Kit assembly test: a closed 4-wall room tiles edge-to-edge with exact seam alignment.

## 8. Acceptance checks (all checks pass before commit)

- Bounding box of each piece matches the manifest value to the millimetre.
- Origin sits on the floor plane, centred in X; the +Z face is the visible/front face.
- Implicit unit scale `1.0` and identity rest node transforms.
- Triangles are quads split consistently with positive area and flat outward normals.
- UV density identical across the thickness ladder — checked by comparing two pieces' UV extents.
- `.glb` parses: header magic, chunk lengths multiple of 4, every accessor within its bufferView,
  `POSITION` has `min`/`max`.
- Preview PNG is rasterised directly **from the shipped geometry**.
- `out/manifest.json` regenerated in the same run as the assets.

## 9. Craft commitments

- Crisp chosen faceted edges define every silhouette and surface.
- Every vertex and triangle originates from explicit procedural code in this repository.
- Every claim and citation in documentation corresponds directly to shipped files and verified numbers.
- All files, prompts, commit messages, and asset names focus purely on technical engineering and geometry.

## 10. Handoff

- One commit per numbered step in §7, message states the step number.
- `out/manifest.json` is the inventory: file, kind, exact size in metres, byte count, grid.
- Top of the README keeps a "Where I stopped" block: last completed step, next step, and the exact
  command to resume.
- Ambiguity rule: choose the option that leaves existing assets unmodified, write the choice down
  in the commit message, and keep every check in §8 at full strength.
