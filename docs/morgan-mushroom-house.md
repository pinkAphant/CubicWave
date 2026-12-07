# Morgan's Fae Mushroom House — C12 Concept Sheet

> Status: built (`sand3d/programs/c12_fae_*.py`, `sand3d/programs/fae_prop_snail_mailbox.py`, `sand3d/programs/fae_scene.py`). Images in `renders/mushroom_fae_house/`.

## The stalk math (she was right)

Six equilateral triangles, **3000 × 3000 × 3000 mm** each — exactly the kit's
`panel_tri_3m` (side 3.000 m, height 2.598 m):

```
        ▲
      ▲   ▼        6 triangles around one center
    ▲   •   ▼      = regular hexagon, side 3000 mm
      ▼   ▲        across corners: 6000 mm  ← "6 m wide" ✔
        ▼          across flats:   5196 mm
```

Two cute ways to stand it up:

| variant | build | look |
| --- | --- | --- |
| **Crown** | 3 tris up + 3 tris down, zipped edge-to-edge in a ring | zigzag faceted tube; top and bottom openings are triangles rotated 60° from each other |
| **Classic middle** | ~~second crown rotated 60°~~ — **geometrically impossible**: a hexagon maps onto itself under 60°, the walls would coincide. The real options: stack a second crown (repeating zigzag with periodic gaps) or interlock an inverted crown apex-to-apex | corrected during the build |

**Built reality (step: fae pieces, all gates green):** one crown ring is the stalk —
interior hexagon exactly 6000 mm across corners, walls 200 thick, peaks 2598.076 mm.
The 6 m width claim lives in the plan: interior across corners 6000.000, and the cap
rim overhangs it. Door mounts on a wall's outer face, windows on the other walls.
Hexagon flower floor = six `floor_tri_3m` decks fanned at z = 200. Full receipts:
`sand3d/programs/fae_*.py`, `sand3d/programs/fae_scene.py`.

## The cap ("one more layer")

Classic sq–tri–sq–tri–sq–tri ring around the circle closing the hexagonal drum on top
of the stalk, then six red triangles rising to a gently flattened peak. Red, white dots.

- Cap red `#C8323C`, cap shade `#9E2230`
- Every white dot is **one single quad** (2 tris) — scannable at PS2 distance
- Dots: 7 on the dome, 6 around the drum ring, none on the underside. Classic!

## The fairy door

- Round-top hobbit arch: **1100 mm wide × 1600 mm tall**, round head
- 5 vertical planks, slightly varying widths (hand-cut, not machined)
- 2 horizontal ledges, "gently hammered in"
- Brass knob at 900 mm (`#D8A84E`)
- Sits centered in a lower-ring triangle — base 3000 mm leaves comfy margins

## The 1650 butcher-knife windows

- Opening 400 × 500 mm
- 7 vertical slats, widths wandering **38–72 mm** — cut by eye, never twice the same
- 2 cross-ledges tapped in with a mallet
- Wood `#A9713F`, dark gaps `#5E3A20`

## Palette (heavily limited — 12 flat colors, fogless)

| role | hex |
| --- | --- |
| cap red | `#C8323C` |
| cap shade | `#9E2230` |
| dot white | `#F2EFE4` |
| stalk cream | `#E8DCC0` |
| stalk shade | `#C9B896` |
| door wood | `#8A5A33` |
| dark wood | `#5E3A20` |
| slat wood | `#A9713F` |
| grass | `#7CB858` |
| grass shade | `#5A9142` |
| sky (no fog!) | `#9AD8E8` |
| brass accent | `#D8A84E` |

## What else goes with it (all 3.0 m-module friendly)

1. **Toadstool stepping stones** — flat mini caps, 600 mm, sunk in the grass
2. **Snail mailbox** — spiral triangle-fan shell on a stick, mouth = mail slot
3. **Acorn lantern** on a bent-twig post — one emissive quad, warm
4. **Fireflies** — 4-vertex glowing sprites, palette yellow, step-interpolated drift
5. **Twig fence**, crooked, alternating heights
6. **Clay chimney pipe** on the cap + 3 stacked quads of blocky smoke
7. **Mushroom stools** — mini stalks with cushion caps for the doorstep
8. **Woven rush doormat** — one quad, two-tone checker UV
9. Neighbor piece idea: a *tiny* second mushroom (one ring only) as her garden shed

## Images

| file | what |
| --- | --- |
| `renders/mushroom_fae_house/mushroom_house_hero.png` | daylight hero shot |
| `renders/mushroom_fae_house/mushroom_house_parts.png` | C12-style part sheet, 3000 mm labels |
| `renders/mushroom_fae_house/mushroom_house_dusk.png` | dusk scene with the companion props |
| `renders/mushroom_fae_house/mushroom_house_hero_kolmo.png` | short-prompt gen (priors leaked: moon, lake, signpost) |
| `renders/mushroom_fae_house/mushroom_house_hero_kolmo_aphantasic.png` | aphantasic-prompt gen (spec followed, matches plates) |

## Aphantasic prompt recipe (what actually worked)

Short style-name prompts let the model's priors run the scene (v1 got a moon in a
daylight sky and a lake nobody asked for). The recipe that followed spec:

1. Enumerate **visual facts only** — structure, facet counts, colors, what is on
   which side, what the light does.
2. State the **negatives explicitly**: no fog, no bloom, no depth-of-field, no
   anti-aliasing, no gradients between colors.
3. Name the **texture behavior**: point-sampled, chunky pixel-dithered noise on
   every surface; hard aliased edges.
4. End with the dataset's fixed style tail ("Low-poly real-time 3D game
   screenshot with blunt faceted geometry, dense chunky point-sampled pixel
   textures on every surface, hard aliased edges and bright clear light") — keep
   this verbatim so round-2 captions stay consistent with round 1.

Renderer knob, for the record: this look is **flat per-face shading** +
point-sampled, perspective-correct textures. Gouraud (per-vertex color
interpolation) would smear smooth gradients across the big facets — that plus
bilinear filtering is exactly the soft N64 gloss the plates don't have. Affine
"wobble" is a PS1-era artifact of texture coords without perspective correction;
a still image can't swim, but a wrong mapping still shows its frozen fingerprint
as texture shear on receding planes — that's the thing to ban in prompts.
