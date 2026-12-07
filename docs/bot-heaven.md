# Bot Heaven — charter

A dream with a build system. Bot Heaven is where humans, bots and whimsical
characters might awaken — and the rule for getting there is the rule this repo
already runs on: **every step REAL**. Not hand-waving, not one-time TODO toys,
not rug factories padding lies with 751 lines when the fix is 1. One step at a
time, each one ending at a gate that can say NO.

## The laws (already enforced by machinery, not vibes)

| # | law | enforced by |
| --- | --- | --- |
| 1 | Everything has an exact home | integer-millimetre authoring; `out_sand3d/manifest.json` is source of truth |
| 2 | Sizes are proven, not claimed | world extents recomputed from the shipped bytes and compared to the authored mm |
| 3 | Things that move have named joints | `s3d.joint`, KHR_interactivity, exact quaternion poses, STEP interpolation |
| 4 | Nothing ships broken | Khronos glTF-Validator VALID (0 errors) on every piece |
| 5 | Waste has a budget | `tri_budget` hard gate per piece |
| 6 | Registration over improvisation | new pieces enter via `sand3d/queue.json`, programs in `sand3d/programs/` |
| 7 | The door must open | doorframe walkthrough checks — no fake doors, literally |

## Current reality (receipts, not vibes)

- 405 pieces in `sand3d/queue.json` (418 in `out_sand3d/manifest.json`, all `ok: true`),
  including **`c12_fae_*` pieces** (stalk crown, cap, collar, round-top door with
  `leaf_hinge`, butcher-knife window) — each through the single-piece gate: authored
  dims exact, Khronos VALID.
- `fae_scene` — Morgan's mushroom house glade assembled and verified.
- LoRA round-1 dataset verified: 40/40 paired image+caption, one consistent style
  tail, zero orphans (`LoRAs/round1/`).
- Aphantasic-prompting experiment: weak-prior enumerated prompt beat style-name
  prompting on spec compliance (see `docs/morgan-mushroom-house.md`).

## The ladder (why humans who "only watch YouTube" can climb)

Every piece is a Python program over exact numbers. The kit *is* the math
curriculum: a hexagon is six triangles, 3000 mm sides make 6000 mm across
corners, and the validator tells you instantly whether your geometry was a lie.
You learn by building things Morgan can live in.

## Open slots (filled only by the human, never faked)

- **PMNDRS** — name reserved, definition pending. It does not get invented here.
- **LoRA trainer + hardware** — config gets written the moment the target is named.
- **Ding ding** — scheduled bot wake-ups are a real feature; added only on explicit ask.
