# WO-C12-028 neighborhood MCP delivery

## Delivered boundary

The runtime has four explicit operations:

- `generate_neighborhood`: deterministic furnished, enterable RCI lots by default.
- `scaffold_neighborhood`: the same deterministic plan with structure-only content and no furniture or functional-door claim.
- `edit_neighborhood`: a per-lot patch with expected-revision checking, exact poses, and operation-ID replay.
- `validate_neighborhood`: static asset, exact-pose, bounds, road-clearance, overlap, access, furnishing, door, and traversal-contract receipts.

The public operation entry point is `NeighborhoodOperationService` in `threejs-khr-world/src/core/neighborhoodOperations.ts`. It accepts a `NeighborhoodRuntimeAdapter` from `neighborhoodRuntimeAdapter.ts`.

`NeighborhoodThreeSceneAdapter` in `threejs-khr-world/src/core/neighborhoodThreeSceneAdapter.ts` is the new isolated scene implementation. It owns a real `THREE.Scene`, loads shipped GLB bytes with `node:fs/promises.readFile` and `@khr3/core.loadKhrGlb`, clones shared templates, applies exact C12 lot poses, and checks revision again inside its queued commit. It does not create or modify a protected ECS or Rapier world.

Every operation response contains:

- `recipe`, using `khr3.c12.neighborhood-recipe` version 1 and `@khr3/c12` `PiecePoseJSON` values;
- `assetRefs`, naming the real WO-C12-011 queue IDs, programs, grammars, expanded recipes, and expected GLB paths;
- `warnings`, `validationReceipts`, and `resourceCounts`;
- explicit `liveTraversalProven: false` and `glbReloadProven: false` values retained by the original operation-result contract. The separate real-scene receipt, not that legacy flag, records the isolated GLB reload evidence.

## Exact planning contract

Bounds and integer road-node coordinates use 0.25 m steps. A road node may instead provide an exact `position` vector in metres, which permits irrational `sqrt(3)` coordinates and all twelve C12 road headings. The 30-degree test uses both frontage sides and exact pose round trips. Unsupported headings fail rather than being approximately snapped.

Building footprints and road prisms use exact C12 arithmetic for overlap and bounds checks. Generated lots retain front and rear/service access metadata, authored joint names, aperture dimensions, furniture counts, and stair counts from the expanded RCI recipes.

Edits can change `assetId`, `density`, `furnishingLevel`, `palette`, `skinPack`, or the complete exact `pose`. Unrelated lot recipes are preserved. Invalid asset IDs, stale revisions, overlaps, road intersections, and out-of-bounds edits are rejected before mutation. Replaying the same operation ID and identical request returns the original result without another commit; reusing that ID for different input fails.

The operation-ID replay cache is process-local. Durable replay and world persistence belong to the adapter. The isolated adapter compares the expected revision after asynchronous GLB preparation and immediately before scene mutation.

## Real isolated scene behavior

The 16-building proof loads eight unique shipped GLBs into templates and creates 16 lot bundles and roots. Scene inspection checks exact C12 positions and quaternions, finite transforms, recipe validation and overlap checks, all expected joint names, revolute/prismatic kinds, unit finite axes, and finite ordered limits.

A one-lot edit prepares the replacement before mutation, swaps only that lot root, and preserves the other 15 JavaScript root identities. Stale, unknown-asset, overlapping, and injected GLB-read-failure cases leave the actual scene roots, revision, and stored recipes unchanged. Validation performs no load or commit.

Scaffolding is not a relabeled full GLB. The adapter removes explicitly classified furniture meshes and every articulated door group from structure-only clones. Its scene inspection requires zero furniture meshes and zero articulated groups while retaining structural meshes.

Clone disposal preserves shared template resources. Template disposal releases unique resources once. Three complete dispose/reload cycles produced identical bounded resource counts and zero registered resources after each disposal.

## Verification

From `threejs-khr-world`:

```sh
node --import tsx --test tests/neighborhoodGenerator.test.ts tests/neighborhoodOperationSchemas.test.ts tests/neighborhoodSceneAdapter.test.ts
npm run lint
node --import tsx scripts/neighborhoodBenchmark.ts
node --import tsx scripts/neighborhoodSceneProof.ts
```

Final focused result: **27 tests passed, 0 failed**. `npm run lint` (`tsc --noEmit`) passed. The npm warning about the user-level `minimum-release-age` setting is recorded unchanged in the lint receipt.

The benchmark cross-check passed for **14 standalone RCI assets, 42 expanded recipes, and 141 door contracts**. The read-only queue fragment and RCI recipes were not modified.

## Separate in-memory plan timing

Machine: Apple M1 Pro, arm64 macOS, 8 logical CPUs, 34,359,738,368 bytes memory, Node.js v26.5.1. The original plan benchmark loaded the modules and completed one warm-up before 12 measured runs.

| Measurement | Mean | p50 | p95 | Min | Max |
|---|---:|---:|---:|---:|---:|
| Recipe generation | 5.566253 ms | 5.026250 ms | 8.971750 ms | 3.837834 ms | 8.971750 ms |
| Scene-ready plan | 12.119996 ms | 11.662708 ms | 16.072416 ms | 8.470291 ms | 16.072416 ms |

Scene-ready plan time covers operation validation, exact generation, asset-reference resolution, an in-memory compare-and-swap adapter commit, and exact serialize/parse round trip. It excludes GLB I/O and must not be confused with the actual-load timings below.

The deterministic recipe SHA-256 is `154964cacaca7a0a1815a37376840555e9bbbaf241f3238cc43a1dc96465c7a7`.

Resource contracts:

- 16 lots: 7 residential, 2 commercial, 7 industrial;
- 8 unique asset references;
- 54 functional door contracts;
- 58 furniture items and 3 stairs;
- 31,000 combined authored triangle budget, not a measured GPU triangle count.

## Actual shipped-GLB timing and resources

The real-scene proof uses the same machine and deterministic recipe. “Cold” means the first adapter and GLB reads in the proof process; OS file-cache temperature is not claimed. Reloads are new adapters with fresh file reads in the same process after complete disposal.

First actual scene load:

| Measurement | Time |
|---|---:|
| File reads | 67.971583 ms |
| KHR parsing | 210.758917 ms |
| Clone and attach | 39.393543 ms |
| Adapter scene-ready total | 328.788666 ms |
| End-to-end operation | 378.471750 ms |

Across the first load and three reloads, mean actual scene-ready time was **214.041593 ms** (range **100.058458–328.788666 ms**), mean file-read time was **43.034885 ms**, mean KHR parse time was **132.823647 ms**, and mean end-to-end time was **239.331583 ms**. These four samples are separate from the 12-run in-memory plan benchmark.

The first load read **8 files totaling 1,929,860 bytes**. The cached-template edit read no files and completed adapter scene replacement in **7.620875 ms**.

Bounded unique Three.js object counts on every load:

- 8 templates, 16 lot bundles, and 16 scene roots;
- 778 geometries;
- 101 materials;
- 0 texture objects in these particular shipped assets.

Texture counts describe unique Three.js texture objects only. They are not decoded-image or GPU-upload evidence. Every disposal produced zero templates, lot bundles, scene roots, geometries, materials, and texture objects in the adapter registry.

Before the edit, inspection found **54 articulated joints: 51 revolute and 3 prismatic**. After replacing the warehouse with a cottage, it found **53: 51 revolute and 2 prismatic**. These are metadata, scene-node, axis, and limit checks, not joint-motion sweeps.

## Before/after render proof

Blender **5.2.0 LTS** rendered `renders/before-edit.png` and `renders/after-edit.png` at **1600 × 1100** using `BLENDER_EEVEE`. Both images use the same orthographic camera and lighting rig and were generated directly from the exact recipes and shipped GLBs. The report records the complete command, build hash, camera, every imported lot transform, and source paths.

- Before recipe SHA-256: `154964cacaca7a0a1815a37376840555e9bbbaf241f3238cc43a1dc96465c7a7`.
- After recipe SHA-256: `ae555972f12277ac9fbd2d4c248fa5d2661bc82c6b6d0ca3a52b43ac818ec77f`.
- Changed lot: `lot-003`, from `c12_rci_warehouse_12x18` to `c12_rci_cottage_6x6`, with an unchanged pose.
- Visual review confirmed full-street framing and the warehouse-to-cottage change. Pixel differences are bounded to `[922, 385, 1257, 617]` in the 1600 × 1100 images.

The ground, road, and curbs are presentation-only objects named explicitly in the render receipt. No `.blend` file was saved.

## Remaining integration and physics gap

Protected runtime/ECS/package/`window.KHR3` files were not edited. This delivery proves an **isolated** real Three.js scene, not installation into the protected live world. It does not claim protected ECS integration, GPU upload, physics joint sweeps, or player/vehicle traversal. The passing traversal receipt remains a static metadata and plan-geometry contract.

## Contents

- `examples/`: actual request/response pairs for all four operations.
- `schemas/`: JSON Schema 2020-12 documents exported by the runtime.
- `recipes/before-edit.json` and `recipes/after-edit.json`: exact inputs used by the scene and render proof.
- `16-building-report.json`: original in-memory plan timings, counts, validation, and source cross-check.
- `receipts/real-scene-proof.json`: actual file/parse/attach timings, resource bounds, root identities, inspections, and reloads.
- `receipts/blender-render-proof.json`: exact Blender command/version, recipe hashes, lot transforms, camera, and render provenance.
- `receipts/render-visual-review.json`: visual and pixel-difference review.
- `renders/before-edit.png` and `renders/after-edit.png`: matched 16-building views.
- `render_neighborhood_proof.py`: reproducible headless Blender import/render script.
- `receipts/focused-tests.txt`: final 27-test output.
- `receipts/lint.txt`: final passing TypeScript lint output.
- `receipts/source-crosscheck.json`: RCI queue/recipe comparison.
- `receipts/verification-summary.json`: compact final status and integration boundary.
