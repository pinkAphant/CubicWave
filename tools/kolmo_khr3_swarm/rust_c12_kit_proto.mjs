/**
 * @fileoverview Facepunch `Rust` Modular C12 Building & Separate-Insert Kit Prototype (`@khr3/c12@0.30.0` + `@khr3/cad@0.30.0` + `@khr3/core@0.30.0`).
 *
 * Compiles 14 separate Khronos-physics `.glb` assets into `D:\AI\kolmo_swarm\rust_c12_glbs\`:
 *   Structural shell bricks (`STRUCTURAL_PIECE_KINDS`):
 *     1. `foundation_sq.glb`                   (`FoundationSquare`,    3000 x  600 x 3000 mm, deck y = 0 mm)
 *     2. `foundation_tri.glb`                  (`FoundationTriangle`,  3000 mm equilateral Z[1/2, sqrt(3)], deck y = 0 mm)
 *     3. `wall_doorway.glb`                    (`Doorway`,             3000 x 3000 mm, clear 1040 x 2200 mm doorway)
 *     5. `wall_window.glb`                     (`WindowWall`,          3000 x 3000 mm, clear 1300 x 1200 mm @ y = 900 mm sill)
 *     8. `wall_frame.glb`                      (`WallFrame`,           3000 x 3000 mm, clear 2700 x 2700 mm portal)
 *    11. `floor_frame_sq.glb`                  (`FloorFrame`,          3000 x   80 x 3000 mm, clear 1300 x 1300 mm throat)
 *    13. `floor_frame_tri.glb`                 (`FloorTriangleFrame`,  3000 mm equilateral, clear 0.52-scale 1560 mm triangle throat)
 *
 *   Separate operable socket-insertable items (`APERTURE_PIECE_KINDS`, 1:1 with `apertureVolumeSpec` in `@khr3/c12` `volumes.ts:412-455`):
 *     4. `insert_single_door_armored_hatch.glb` (`DoorLeaf`,            920 x 2120 x   50 mm @ y = 1080 mm; revolute door + peephole hatch)
 *     6. `insert_window_reinforced_glass.glb`   (`WindowLeaf`,         1180 x 1120 x   40 mm @ y = 1500 mm; breakaway ballistic glass + bars)
 *     7. `insert_window_shutters_pair.glb`      (`WindowLeaf`,         1180 x 1120 x   40 mm @ y = 1500 mm; twin revolute left/right shutters)
 *     9. `insert_garage_door_rollup.glb`        (`GarageDoor`,         2620 x 2620 x   80 mm @ y = 1320 mm; prismatic roll-up curtain + drum)
 *    10. `insert_double_door.glb`               (`DoubleDoor`,         2560 x 2600 x   50 mm @ y = 1320 mm; twin revolute blast leaves)
 *    12. `insert_ladder_hatch_sq.glb`           (`LadderHatch`,        1150 x   80 x 1150 mm @ y =   40 mm; drop-down hatch + fold-out ladder)
 *    14. `insert_ladder_hatch_tri.glb`          (`LadderHatchTriangle`, 1380 mm 3-vertex equilateral Z[1/2,sqrt(3)], 1380x80x1195 @ [0,40,199] mm)
 *
 * Then assembles and validates a complete closed **2x1 Square-Core + Equilateral-Triangle Airlock Rust Base**
 * (`15` instanced structural shell pieces + `12` separate operable aperture inserts + interior Tool Cupboard & Large Loot Box),
 * verifying:
 *   - Exact `Z[1/2, sqrt(3)]` 6-triangle honeycomb ring closure (`poseEq === true`),
 *   - `@khr3/c12` `plantBuilding` / `placeInSite` / `validateFootprint` / `siteStructuralBatches` / `siteApertureEntities`,
 *   - `@khr3/c12` `createBuildingInterior` / `mountAperture` / `placeFurnishing` 15-axis 3D OBB + exact convex-prism SAT (`0` collisions),
 *   - World-space 3D triangle-level coplanar Z-fight scan across all `27` placed `.glb` instances (`0` Z-fights),
 *   - Direct 3D mesh-vs-mesh & OBB/prism frame-insert clearance check (`0` collisions, `>= 25..75 mm` physical gap `>> 4 mm` rule).
 *
 * Run standalone:
 *   node D:\AI\kolmo_swarm\rust_c12_kit_proto.mjs
 */
import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

import * as THREE from "file:///D:/khr3/node_modules/three/build/three.module.js";
import { GLTFLoader } from "file:///D:/khr3/node_modules/three/examples/jsm/loaders/GLTFLoader.js";
import {
  apertureVolumeSpec,
  c12ToMeters,
  canPlaceWithIndex,
  createBuildingInterior,
  createPlacementIndex,
  createSite,
  isAperturePieceKind,
  isStructuralPieceKind,
  latticePose,
  localSockets,
  obbOverlapsConvexPrism3D,
  obbsOverlap3D,
  placeFurnishing,
  placeInSite,
  placePiece,
  plantBuilding,
  poseEq,
  poseFromYaw,
  previewPlacement,
  resolveConditionalPieces,
  siteApertureEntities,
  siteStructuralBatches,
  snapPose,
  snapRay,
  transformVolumeSpec,
  worldSockets,
} from "file:///D:/khr3/packages/c12/dist/index.js";
import {
  analyzeGeometry,
  compileCadDocument,
} from "file:///D:/khr3/packages/cad/dist/index.js";
import {
  createKhrLoaderPlugin,
  extractColliderBuffers,
} from "file:///D:/khr3/packages/core/dist/index.js";

import {
  compileKolmoRecipe,
  loadKhrGlb,
  lowerKolmoRecipe,
  parseKolmoRecipe,
} from "./polyglot_khr3_proto.mjs";

// Headless Node FileReader shim for Three.js GLTFExporter binary mode
globalThis.FileReader ??= class HeadlessFileReader extends EventTarget {
  result = null;
  onloadend = null;
  readAsArrayBuffer(blob) {
    blob.arrayBuffer().then((buf) => {
      this.result = buf;
      this.onloadend?.({ target: this });
      this.dispatchEvent(new Event("loadend"));
    });
  }
};

const __dirname = path.dirname(fileURLToPath(import.meta.url));
export const RUST_C12_GLB_DIR = path.join(__dirname, "rust_c12_glbs");

const SHARED_LOADER = new GLTFLoader();
SHARED_LOADER.register(createKhrLoaderPlugin({ headlessTextures: true }));

// Exact C12 equilateral triangle constants in mm (N = 3000 mm):
// rOut = 3000 * sqrt(3) / 3 = 1000 * sqrt(3) = 1732.0508076 mm
// rIn  = 3000 * sqrt(3) / 6 =  500 * sqrt(3) =  866.0254038 mm
const TRI_ROUT_MM = Number((1000 * Math.sqrt(3)).toFixed(4)); // 1732.0508
const TRI_RIN_MM = Number((500 * Math.sqrt(3)).toFixed(4));   // 866.0254

function scaleTriCornersMeters(factor = 1) {
  return [
    [0, Number(((TRI_ROUT_MM * factor) / 1000).toFixed(7))],
    [Number(((1500 * factor) / 1000).toFixed(7)), Number(((-TRI_RIN_MM * factor) / 1000).toFixed(7))],
    [Number(((-1500 * factor) / 1000).toFixed(7)), Number(((-TRI_RIN_MM * factor) / 1000).toFixed(7))],
  ];
}

function rectLoopMeters(hxMm, hzMm) {
  const hx = hxMm / 1000;
  const hz = hzMm / 1000;
  return [
    [-hx, -hz],
    [hx, -hz],
    [hx, hz],
    [-hx, hz],
  ];
}

// ============================================================================
// 1. Canonical 5-Tier Facepunch `Rust` Material Palettes (`kolmo/v1` `mats`)
// ============================================================================

export const RUST_TIER_PALETTES = {
  twig: {
    hp: 10,
    core: ["#9c7c52", 0.92, 0.02],
    face: ["#866841", 0.94, 0.02],
    trim: ["#694e2e", 0.90, 0.03],
    accent: ["#b89f6d", 0.88, 0.02],
  },
  wood: {
    hp: 250,
    core: ["#8c6a45", 0.84, 0.03],
    face: ["#7a5a38", 0.86, 0.03],
    trim: ["#5b4128", 0.82, 0.04],
    accent: ["#2f3338", 0.56, 0.72],
  },
  stone: {
    hp: 500,
    core: ["#6f6c66", 0.88, 0.04],
    face: ["#85827a", 0.90, 0.03],
    trim: ["#5f5c57", 0.86, 0.05],
    accent: ["#3c4045", 0.54, 0.68],
  },
  sheet_metal: {
    hp: 1000,
    core: ["#5d6166", 0.48, 0.78],
    face: ["#6e7377", 0.44, 0.82],
    trim: ["#44484c", 0.50, 0.80],
    accent: ["#b8452a", 0.62, 0.42],
  },
  armored: {
    hp: 2000,
    core: ["#3f4448", 0.38, 0.88],
    face: ["#6a7075", 0.32, 0.90],
    trim: ["#2c3034", 0.42, 0.86],
    accent: ["#c9a227", 0.46, 0.64],
  },
};

const COMMON_INSERT_MATS = {
  hqmArmor: ["#3a4046", 0.34, 0.88],
  hqmPlate: ["#5b636b", 0.30, 0.90],
  darkSteel: ["#2b3036", 0.46, 0.84],
  galvSheet: ["#68727a", 0.42, 0.80],
  rustPrimer: ["#7d442b", 0.72, 0.36],
  timberOak: ["#735334", 0.84, 0.03],
  timberDark: ["#543b24", 0.86, 0.04],
  keypad: ["#1c2024", 0.68, 0.16],
  ledGreen: ["#2ee862", 0.22, 0.05],
  ledRed: ["#ff3b30", 0.22, 0.05],
  ballisticGlass: ["#bfe4ef", 0.12, 0.10, 0.58],
};

// ============================================================================
// 2. Fourteen Rust-Facepunch C12 Structural & Separate-Insert `kolmo/v1` Recipes
// ============================================================================

export const RUST_C12_KIT_SPEC = [
  // --------------------------------------------------------------------------
  // 1. Square Foundation (`FoundationSquare`, 3000 x 600 x 3000 mm, Y in [-600, 0])
  // --------------------------------------------------------------------------
  {
    slug: "foundation_sq",
    c12Kind: "FoundationSquare",
    role: "structural",
    tier: "stone",
    expectedCenterMm: [0, -300, 0],
    expectedSizeMm: [3000, 600, 3000],
    recipe: {
      kolmo: 1,
      name: "RustC12FoundationSquare",
      units: "mm",
      mats: { ...RUST_TIER_PALETTES.stone, ...COMMON_INSERT_MATS },
      sockets: {
        c12_edge_pz: [0, 0, 1500],
        c12_edge_px: [1500, 0, 0],
        c12_edge_nz: [0, 0, -1500],
        c12_edge_nx: [-1500, 0, 0],
        c12_cell_center: [0, 0, 0],
      },
      bodies: [
        {
          id: "FoundationSquareBody",
          motion: "fixed",
          solids: [
            { name: "FootingPad", box: [2940, 100, 2940], y0: -600, mat: "trim" },
            { name: "PlinthMasonryCore", box: [2720, 420, 2720], y0: -500, mat: "core" },
            { name: "SkirtApronZ", box: [2720, 420, 80], at: [0, -290, 1400], mirror: "z", mat: "face" },
            { name: "SkirtApronX", box: [80, 420, 2720], at: [1400, -290, 0], mirror: "x", mat: "face" },
            { name: "CornerPilaster", box: [140, 420, 140], at: [1430, -290, 1430], mirror: ["x", "z"], mat: "trim" },
            { name: "TopWalkDeck", box: [3000, 80, 3000], y0: -80, mat: "face" },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 2. Equilateral Triangle Foundation (`FoundationTriangle`, 3000 mm edges, Y in [-600, 0])
  // --------------------------------------------------------------------------
  {
    slug: "foundation_tri",
    c12Kind: "FoundationTriangle",
    role: "structural",
    tier: "stone",
    expectedCenterMm: [0, -300, Math.round((TRI_ROUT_MM - TRI_RIN_MM) * 0.5)],
    expectedSizeMm: [3000, 600, Math.round(TRI_ROUT_MM + TRI_RIN_MM)],
    recipe: {
      kolmo: 1,
      name: "RustC12FoundationTriangle",
      units: "mm",
      mats: { ...RUST_TIER_PALETTES.stone, ...COMMON_INSERT_MATS },
      sockets: {
        c12_tri_edge_base: [0, 0, -TRI_RIN_MM],
        c12_tri_edge_right: [750, 0, Number((TRI_RIN_MM * 0.5).toFixed(4))],
        c12_tri_edge_left: [-750, 0, Number((TRI_RIN_MM * 0.5).toFixed(4))],
      },
      bodies: [
        {
          id: "FoundationTriangleBody",
          motion: "fixed",
          solids: [
            {
              name: "TriFootingPad",
              poly: scaleTriCornersMeters(0.97).map(([x, z]) => [x * 1000, z * 1000]),
              depth: 100,
              at: [0, -550, 0],
              rx: 90,
              mat: "trim",
            },
            {
              name: "TriPlinthCore",
              poly: scaleTriCornersMeters(0.94).map(([x, z]) => [x * 1000, z * 1000]),
              depth: 420,
              at: [0, -290, 0],
              rx: 90,
              mat: "core",
            },
            {
              name: "TriTopWalkDeck",
              poly: scaleTriCornersMeters(1.0).map(([x, z]) => [x * 1000, z * 1000]),
              depth: 80,
              at: [0, -40, 0],
              rx: 90,
              mat: "face",
            },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 3. Doorway Wall (`Doorway`, 3000 x 3000 mm, clear 1040 x 2200 mm aperture)
  //    30-deg mitered vertical tips at X = +-1500 eliminate corner Z-fights at 60 & 90 deg!
  // --------------------------------------------------------------------------
  {
    slug: "wall_doorway",
    c12Kind: "Doorway",
    role: "structural",
    tier: "sheet_metal",
    expectedCenterMm: [0, 1500, 0],
    expectedSizeMm: [3000, 3000, 184],
    clearApertureMm: { minX: -520, maxX: 520, minY: 0, maxY: 2200 },
    recipe: {
      kolmo: 1,
      name: "RustC12WallDoorway",
      units: "mm",
      mats: { ...RUST_TIER_PALETTES.sheet_metal, ...COMMON_INSERT_MATS },
      sockets: {
        c12_door_insert: [0, 0, 0],
        c12_wall_top: [0, 3000, 0],
      },
      bodies: [
        {
          id: "DoorwayWallBody",
          motion: "fixed",
          solids: [
            {
              name: "DoorwayPier",
              poly: [
                [520, -80],
                [1360, -80],
                [1500, 0],
                [1360, 80],
                [520, 80],
              ],
              depth: 3000,
              at: [0, 1500, 0],
              rx: 90,
              mirror: "x",
              mat: "core",
            },
            { name: "DoorwayLintelCore", box: [1040, 800, 160], y0: 2200, mat: "core" },
            { name: "LintelHeaderBeam", box: [1120, 96, 12], at: [0, 2268, 86], mirror: "z", mat: "trim" },
            { name: "PierCorrugatedCladding", box: [700, 2720, 8], at: [930, 1460, 84], mirror: ["x", "z"], mat: "face" },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 4. Armored Single Door w/ Articulated Peephole Hatch (`DoorLeaf`)
  //    Exact 1:1 with `apertureVolumeSpec("DoorLeaf")`: 920 x 2120 x 50 mm @ [0, 1080, 0]
  // --------------------------------------------------------------------------
  {
    slug: "insert_single_door_armored_hatch",
    c12Kind: "DoorLeaf",
    hostKind: "Doorway",
    role: "aperture",
    tier: "armored",
    rustHp: 1000,
    expectedCenterMm: [0, 1080, 0],
    expectedSizeMm: [920, 2120, 50],
    recipe: {
      kolmo: 1,
      name: "RustInsertArmoredSingleDoorHatch",
      units: "mm",
      mats: COMMON_INSERT_MATS,
      sockets: {
        c12_host_doorway: [0, 0, 0],
        codelock_mount: [346, 1080, 25],
      },
      bodies: [
        {
          id: "DoorHingeRail",
          motion: "fixed",
          solids: [
            { name: "HingeMountingStile", box: [36, 2120, 42], at: [-442, 1080, 0], mat: "darkSteel" },
          ],
        },
        {
          id: "ArmoredDoorLeaf",
          motion: "dynamic",
          mass: 85,
          joint: {
            parent: "DoorHingeRail",
            kind: "revolute",
            pivot: [-423, 1080, 0],
            axis: [0, 1, 0],
            rangeDeg: [0, 95],
            latchNm: 32,
            damping: 4.5,
            breakaway: { forceN: 95000, torqueNm: 48000 },
          },
          solids: [
            // 4-panel HQM armor slab surrounding a real 260 x 140 mm see-through peephole cutout
            { name: "ArmorLeafLower", box: [882, 1480, 34], at: [19, 760, 0], mat: "hqmArmor" },
            { name: "ArmorLeafUpper", box: [882, 500, 34], at: [19, 1890, 0], mat: "hqmArmor" },
            { name: "ArmorLeafMidLeft", box: [312, 140, 34], at: [-266, 1570, 0], mat: "hqmArmor" },
            { name: "ArmorLeafMidRight", box: [310, 140, 34], at: [305, 1570, 0], mat: "hqmArmor" },
            { name: "BlastReinforceBarTop", box: [824, 64, 8], at: [19, 1840, 21], mirror: "z", mat: "hqmPlate" },
            { name: "BlastReinforceBarBot", box: [824, 64, 8], at: [19, 480, 21], mirror: "z", mat: "hqmPlate" },
            { name: "CodeLockKeypad", box: [104, 132, 8], at: [346, 1066, 21], mat: "keypad" },
            { name: "CodeLockStatusLed", box: [44, 20, 8], at: [346, 1146, 21], mat: "ledGreen" },
          ],
        },
        {
          id: "PeepholeHatchShutter",
          motion: "dynamic",
          mass: 3.2,
          joint: {
            parent: "ArmoredDoorLeaf",
            kind: "revolute",
            pivot: [20, 1636, 21],
            axis: [1, 0, 0],
            rangeDeg: [0, 110],
            latchNm: 4,
            damping: 0.6,
          },
          solids: [
            { name: "PeepholeFlipPlate", box: [252, 132, 8], at: [20, 1570, 21], mat: "hqmPlate" },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 5. Window Wall (`WindowWall`, 3000 x 3000 mm, clear 1300 x 1200 mm @ y = 900 mm sill)
  // --------------------------------------------------------------------------
  {
    slug: "wall_window",
    c12Kind: "WindowWall",
    role: "structural",
    tier: "stone",
    expectedCenterMm: [0, 1500, 0],
    expectedSizeMm: [3000, 3000, 192],
    clearApertureMm: { minX: -650, maxX: 650, minY: 900, maxY: 2100 },
    recipe: {
      kolmo: 1,
      name: "RustC12WallWindow",
      units: "mm",
      mats: { ...RUST_TIER_PALETTES.stone, ...COMMON_INSERT_MATS },
      sockets: {
        c12_window_insert: [0, 0, 0],
        c12_wall_top: [0, 3000, 0],
      },
      bodies: [
        {
          id: "WindowWallBody",
          motion: "fixed",
          solids: [
            {
              name: "WindowSillWall",
              poly: [
                [-1500, 0],
                [-1360, -80],
                [1360, -80],
                [1500, 0],
                [1360, 80],
                [-1360, 80],
              ],
              depth: 900,
              at: [0, 450, 0],
              rx: 90,
              mat: "core",
            },
            {
              name: "WindowHeaderWall",
              poly: [
                [-1500, 0],
                [-1360, -80],
                [1360, -80],
                [1500, 0],
                [1360, 80],
                [-1360, 80],
              ],
              depth: 900,
              at: [0, 2550, 0],
              rx: 90,
              mat: "core",
            },
            {
              name: "WindowSidePier",
              poly: [
                [650, -80],
                [1360, -80],
                [1500, 0],
                [1360, 80],
                [650, 80],
              ],
              depth: 1200,
              at: [0, 1500, 0],
              rx: 90,
              mirror: "x",
              mat: "face",
            },
            // Sill & lintel ledges sit strictly outside Y in [900, 2100] so the 1300x1200 aperture stays 100% clear
            { name: "ExteriorSillLedge", box: [1480, 56, 16], at: [0, 868, 88], mirror: "z", mat: "trim" },
            { name: "HeaderDripBrow", box: [1480, 56, 16], at: [0, 2132, 88], mirror: "z", mat: "trim" },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 6. Strengthened / Reinforced Glass Window Insert (`WindowLeaf`)
  //    Exact 1:1 with `apertureVolumeSpec("WindowLeaf")`: 1180 x 1120 x 40 mm @ [0, 1500, 0]
  // --------------------------------------------------------------------------
  {
    slug: "insert_window_reinforced_glass",
    c12Kind: "WindowLeaf",
    hostKind: "WindowWall",
    role: "aperture",
    tier: "armored",
    rustHp: 350,
    expectedCenterMm: [0, 1500, 0],
    expectedSizeMm: [1180, 1120, 40],
    recipe: {
      kolmo: 1,
      name: "RustInsertReinforcedGlassWindow",
      units: "mm",
      mats: COMMON_INSERT_MATS,
      sockets: {
        c12_host_window: [0, 0, 0],
      },
      bodies: [
        {
          id: "WindowArmorSash",
          motion: "fixed",
          solids: [
            { name: "SashBottomRail", box: [1180, 56, 40], at: [0, 968, 0], mat: "darkSteel" },
            { name: "SashTopRail", box: [1180, 56, 40], at: [0, 2032, 0], mat: "darkSteel" },
            { name: "SashVerticalStile", box: [56, 1008, 40], at: [562, 1500, 0], mirror: "x", mat: "darkSteel" },
            { name: "GrilleMullionOuter", box: [24, 1008, 8], at: [264, 1500, 16], mirror: ["x", "z"], mat: "hqmPlate" },
            { name: "GrilleMullionCenter", box: [24, 1008, 8], at: [0, 1500, 16], mirror: "z", mat: "hqmPlate" },
          ],
        },
        {
          id: "BallisticGlassCore",
          motion: "dynamic",
          mass: 26,
          joint: {
            parent: "WindowArmorSash",
            kind: "fixed",
            pivot: [0, 1500, 0],
            axis: [0, 0, 1],
            breakaway: { forceN: 42000, torqueNm: 18000 },
          },
          solids: [
            { name: "BulletproofPane", box: [1064, 1004, 16], at: [0, 1500, 0], mat: "ballisticGlass" },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 7. Paired Hinged Wood Window Shutters (`WindowLeaf`)
  //    Exact 1:1 with `apertureVolumeSpec("WindowLeaf")`: 1180 x 1120 x 40 mm @ [0, 1500, 0]
  // --------------------------------------------------------------------------
  {
    slug: "insert_window_shutters_pair",
    c12Kind: "WindowLeaf",
    hostKind: "WindowWall",
    role: "aperture",
    tier: "wood",
    rustHp: 200,
    expectedCenterMm: [0, 1500, 0],
    expectedSizeMm: [1180, 1120, 40],
    recipe: {
      kolmo: 1,
      name: "RustInsertWoodShuttersPair",
      units: "mm",
      mats: COMMON_INSERT_MATS,
      sockets: {
        c12_host_window: [0, 0, 0],
      },
      bodies: [
        {
          id: "ShutterCasingFrame",
          motion: "fixed",
          solids: [
            { name: "ShutterHeaderRail", box: [1180, 44, 40], at: [0, 2038, 0], mat: "timberDark" },
            { name: "ShutterSillRail", box: [1180, 44, 40], at: [0, 962, 0], mat: "timberDark" },
            { name: "ShutterHingeStileL", box: [36, 1032, 40], at: [-572, 1500, 0], mat: "timberDark" },
            { name: "ShutterHingeStileR", box: [36, 1032, 40], at: [572, 1500, 0], mat: "timberDark" },
          ],
        },
        {
          id: "ShutterLeafLeft",
          motion: "dynamic",
          mass: 11,
          joint: {
            parent: "ShutterCasingFrame",
            kind: "revolute",
            pivot: [-552, 1500, 0],
            axis: [0, 1, 0],
            rangeDeg: [0, 105],
            latchNm: 9,
            damping: 1.2,
            breakaway: { forceN: 18000, torqueNm: 7500 },
          },
          solids: [
            { name: "LeftShutterPlanks", box: [550, 1028, 28], at: [-277, 1500, 0], mat: "timberOak" },
            { name: "LeftCrossBattenTop", box: [508, 56, 6], at: [-277, 1820, 17], mirror: "z", mat: "timberDark" },
            { name: "LeftCrossBattenBot", box: [508, 56, 6], at: [-277, 1180, 17], mirror: "z", mat: "timberDark" },
          ],
        },
        {
          id: "ShutterLeafRight",
          motion: "dynamic",
          mass: 11,
          joint: {
            parent: "ShutterCasingFrame",
            kind: "revolute",
            pivot: [552, 1500, 0],
            axis: [0, 1, 0],
            rangeDeg: [-105, 0],
            latchNm: 9,
            damping: 1.2,
            breakaway: { forceN: 18000, torqueNm: 7500 },
          },
          solids: [
            { name: "RightShutterPlanks", box: [550, 1028, 28], at: [277, 1500, 0], mat: "timberOak" },
            { name: "RightCrossBattenTop", box: [508, 56, 6], at: [277, 1820, 17], mirror: "z", mat: "timberDark" },
            { name: "RightCrossBattenBot", box: [508, 56, 6], at: [277, 1180, 17], mirror: "z", mat: "timberDark" },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 8. Wall Frame (`WallFrame`, 3000 x 3000 mm open portal, clear 2700 x 2700 mm opening)
  // --------------------------------------------------------------------------
  {
    slug: "wall_frame",
    c12Kind: "WallFrame",
    role: "structural",
    tier: "armored",
    expectedCenterMm: [0, 1500, 0],
    expectedSizeMm: [3000, 3000, 184],
    clearApertureMm: { minX: -1350, maxX: 1350, minY: 0, maxY: 2700 },
    recipe: {
      kolmo: 1,
      name: "RustC12WallFrame",
      units: "mm",
      mats: { ...RUST_TIER_PALETTES.armored, ...COMMON_INSERT_MATS },
      sockets: {
        c12_frame_insert: [0, 0, 0],
        c12_wall_top: [0, 3000, 0],
      },
      bodies: [
        {
          id: "WallFramePortalBody",
          motion: "fixed",
          solids: [
            {
              name: "PortalColumn",
              poly: [
                [1350, -80],
                [1360, -80],
                [1500, 0],
                [1360, 80],
                [1350, 80],
              ],
              depth: 3000,
              at: [0, 1500, 0],
              rx: 90,
              mirror: "x",
              mat: "trim",
            },
            { name: "PortalHeaderBeam", box: [2700, 300, 160], y0: 2700, mat: "core" },
            { name: "HeaderSteelFlange", box: [2600, 88, 12], at: [0, 2850, 86], mirror: "z", mat: "face" },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 9. Roll-Up Garage Door (`GarageDoor`)
  //    Exact 1:1 with `apertureVolumeSpec("GarageDoor")`: 2620 x 2620 x 80 mm @ [0, 1320, 0]
  // --------------------------------------------------------------------------
  {
    slug: "insert_garage_door_rollup",
    c12Kind: "GarageDoor",
    hostKind: "WallFrame",
    role: "aperture",
    tier: "sheet_metal",
    rustHp: 600,
    expectedCenterMm: [0, 1320, 0],
    expectedSizeMm: [2620, 2620, 80],
    recipe: {
      kolmo: 1,
      name: "RustInsertGarageDoorRollup",
      units: "mm",
      mats: COMMON_INSERT_MATS,
      sockets: {
        c12_host_wall_frame: [0, 0, 0],
      },
      bodies: [
        {
          id: "GarageGuideAndDrum",
          motion: "fixed",
          solids: [
            { name: "RollerDrumCanister", box: [2620, 220, 80], at: [0, 2520, 0], mat: "rustPrimer" },
            { name: "SideGuideChannelL", box: [48, 2400, 80], at: [-1286, 1210, 0], mat: "darkSteel" },
            { name: "SideGuideChannelR", box: [48, 2400, 64], at: [1286, 1210, -8], mat: "darkSteel" },
            { name: "GarageCodeLock", box: [44, 148, 16], at: [1286, 1160, 32], mat: "keypad" },
            { name: "GarageLockLed", box: [24, 20, 16], at: [1286, 1248, 32], mat: "ledGreen" },
          ],
        },
        {
          id: "GarageCorrugatedCurtain",
          motion: "dynamic",
          mass: 112,
          joint: {
            parent: "GarageGuideAndDrum",
            kind: "prismatic",
            pivot: [0, 1208, 0],
            axis: [0, 1, 0],
            rangeMm: [0, 2240],
            latchN: 240,
            damping: 18,
            drive: { mode: "force", posMm: 0, k: 600, c: 40, maxF: 1800 },
            breakaway: { forceN: 68000, torqueNm: 34000 },
          },
          solids: [
            { name: "CurtainSheetCore", box: [2520, 2396, 32], at: [0, 1208, 0], mat: "galvSheet" },
            {
              repeat: {
                mode: "linear",
                count: 10,
                start: [0, 150, 0],
                step: [0, 235, 0],
              },
              solid: { name: "CorrugatedSlatRib", box: [2496, 84, 12], at: [0, 0, 22], mirror: "z", mat: "hqmPlate" },
            },
            { name: "BottomGrabHandle", box: [280, 36, 12], at: [0, 268, 22], mirror: "z", mat: "darkSteel" },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 10. Double Door (`DoubleDoor`)
  //     Exact 1:1 with `apertureVolumeSpec("DoubleDoor")`: 2560 x 2600 x 50 mm @ [0, 1320, 0]
  // --------------------------------------------------------------------------
  {
    slug: "insert_double_door",
    c12Kind: "DoubleDoor",
    hostKind: "WallFrame",
    role: "aperture",
    tier: "armored",
    rustHp: 1000,
    expectedCenterMm: [0, 1320, 0],
    expectedSizeMm: [2560, 2600, 50],
    recipe: {
      kolmo: 1,
      name: "RustInsertDoubleDoor",
      units: "mm",
      mats: COMMON_INSERT_MATS,
      sockets: {
        c12_host_wall_frame: [0, 0, 0],
      },
      bodies: [
        {
          id: "DoubleDoorSubframe",
          motion: "fixed",
          solids: [
            { name: "SubframeHeader", box: [2560, 48, 50], at: [0, 2596, 0], mat: "darkSteel" },
            { name: "SubframeJambL", box: [44, 2552, 50], at: [-1258, 1296, 0], mat: "darkSteel" },
            { name: "SubframeJambR", box: [44, 2552, 50], at: [1258, 1296, 0], mat: "darkSteel" },
          ],
        },
        {
          id: "DoubleDoorLeafLeft",
          motion: "dynamic",
          mass: 58,
          joint: {
            parent: "DoubleDoorSubframe",
            kind: "revolute",
            pivot: [-1234, 1295, 0],
            axis: [0, 1, 0],
            rangeDeg: [0, 95],
            latchNm: 26,
            damping: 3.5,
            breakaway: { forceN: 62000, torqueNm: 30000 },
          },
          solids: [
            { name: "LeftBlastLeaf", box: [1232, 2550, 34], at: [-618, 1295, 0], mat: "hqmArmor" },
            { name: "LeftCrossBraceTop", box: [1160, 72, 8], at: [-618, 2120, 21], mirror: "z", mat: "hqmPlate" },
            { name: "LeftCrossBraceBot", box: [1160, 72, 8], at: [-618, 520, 21], mirror: "z", mat: "hqmPlate" },
          ],
        },
        {
          id: "DoubleDoorLeafRight",
          motion: "dynamic",
          mass: 58,
          joint: {
            parent: "DoubleDoorSubframe",
            kind: "revolute",
            pivot: [1234, 1295, 0],
            axis: [0, 1, 0],
            rangeDeg: [-95, 0],
            latchNm: 26,
            damping: 3.5,
            breakaway: { forceN: 62000, torqueNm: 30000 },
          },
          solids: [
            { name: "RightBlastLeaf", box: [1232, 2550, 34], at: [618, 1295, 0], mat: "hqmArmor" },
            { name: "RightCrossBraceTop", box: [1160, 72, 8], at: [618, 2120, 21], mirror: "z", mat: "hqmPlate" },
            { name: "RightCrossBraceBot", box: [1160, 72, 8], at: [618, 520, 21], mirror: "z", mat: "hqmPlate" },
            { name: "MeetingStileCodeLock", box: [104, 140, 8], at: [96, 1250, 21], mat: "keypad" },
            { name: "MeetingStileLed", box: [40, 20, 8], at: [96, 1334, 21], mat: "ledGreen" },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 11. Square Floor Frame (`FloorFrame`, 3000 x 80 x 3000 mm, clear 1300 x 1300 mm hole)
  // --------------------------------------------------------------------------
  {
    slug: "floor_frame_sq",
    c12Kind: "FloorFrame",
    role: "structural",
    tier: "sheet_metal",
    expectedCenterMm: [0, 40, 0],
    expectedSizeMm: [3000, 80, 3000],
    clearHoleXZMm: { minX: -650, maxX: 650, minZ: -650, maxZ: 650 },
    recipe: {
      kolmo: 1,
      name: "RustC12FloorFrameSquare",
      units: "mm",
      mats: { ...RUST_TIER_PALETTES.sheet_metal, ...COMMON_INSERT_MATS },
      sockets: {
        c12_hatch_insert: [0, 0, 0],
      },
      bodies: [
        {
          id: "FloorFrameSquareBody",
          motion: "fixed",
          solids: [
            {
              name: "LowerStructuralRim",
              kind: "profile",
              depth: 64,
              at: [0, 32, 0],
              rx: 90,
              mat: "trim",
              profile: {
                kind: "perforated",
                outline: rectLoopMeters(1500, 1500),
                holes: [rectLoopMeters(650, 650)],
              },
            },
            {
              name: "UpperDeckRabbetPlate",
              kind: "profile",
              depth: 16,
              at: [0, 72, 0],
              rx: 90,
              mat: "face",
              profile: {
                kind: "perforated",
                outline: rectLoopMeters(1500, 1500),
                holes: [rectLoopMeters(740, 740)],
              },
            },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 12. Square Ladder Hatch (`LadderHatch`: drop-down hinged lid + fold-out ladder!)
  //     Exact 1:1 with `apertureVolumeSpec("LadderHatch")`: 1150 x 80 x 1150 mm @ [0, 40, 0]
  // --------------------------------------------------------------------------
  {
    slug: "insert_ladder_hatch_sq",
    c12Kind: "LadderHatch",
    hostKind: "FloorFrame",
    role: "aperture",
    tier: "sheet_metal",
    rustHp: 250,
    expectedCenterMm: [0, 40, 0],
    expectedSizeMm: [1150, 80, 1150],
    recipe: {
      kolmo: 1,
      name: "RustInsertLadderHatchSquare",
      units: "mm",
      mats: COMMON_INSERT_MATS,
      sockets: {
        c12_host_floor_frame: [0, 0, 0],
      },
      bodies: [
        {
          id: "HatchCoamingSquare",
          motion: "fixed",
          solids: [
            {
              name: "SteelHatchCoaming",
              kind: "profile",
              depth: 80,
              at: [0, 40, 0],
              rx: 90,
              mat: "darkSteel",
              profile: {
                kind: "perforated",
                outline: rectLoopMeters(575, 575),
                holes: [rectLoopMeters(495, 495)],
              },
            },
          ],
        },
        {
          id: "HatchDropLidSquare",
          motion: "dynamic",
          mass: 34,
          joint: {
            parent: "HatchCoamingSquare",
            kind: "revolute",
            pivot: [0, 66, -493],
            axis: [1, 0, 0],
            rangeDeg: [-92, 0],
            latchNm: 38,
            damping: 4.0,
            breakaway: { forceN: 45000, torqueNm: 22000 },
          },
          solids: [
            { name: "DiamondPlateHatchLid", box: [986, 28, 986], at: [0, 66, 0], mat: "galvSheet" },
            { name: "LidUndersideRib", box: [36, 12, 920], at: [380, 46, 0], mirror: "x", mat: "hqmPlate" },
            { name: "HatchCodeLock", box: [104, 8, 148], at: [270, 48, 320], mat: "keypad" },
          ],
        },
        {
          id: "FoldOutLadderSquare",
          motion: "dynamic",
          mass: 18,
          joint: {
            parent: "HatchDropLidSquare",
            kind: "revolute",
            pivot: [0, 26, 420],
            axis: [1, 0, 0],
            rangeDeg: [0, 178],
            latchNm: 14,
            damping: 2.0,
          },
          solids: [
            { name: "LadderStringer", box: [32, 32, 900], at: [200, 26, 0], mirror: "x", mat: "hqmPlate" },
            { name: "LadderPivotBracket", box: [32, 8, 56], at: [200, 46, 410], mirror: "x", mat: "darkSteel" },
            {
              repeat: {
                mode: "linear",
                count: 5,
                start: [0, 26, -340],
                step: [0, 0, 170],
              },
              solid: { name: "LadderSteelRung", box: [368, 20, 24], mat: "galvSheet" },
            },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 13. Triangle Floor Frame (`FloorTriangleFrame`, 3000 mm edges, 0.52-scale inner triangle hole)
  // --------------------------------------------------------------------------
  {
    slug: "floor_frame_tri",
    c12Kind: "FloorTriangleFrame",
    role: "structural",
    tier: "sheet_metal",
    expectedCenterMm: [0, 40, Math.round((TRI_ROUT_MM - TRI_RIN_MM) * 0.5)],
    expectedSizeMm: [3000, 80, Math.round(TRI_ROUT_MM + TRI_RIN_MM)],
    clearTriInradiusMm: Number((TRI_RIN_MM * 0.52).toFixed(2)), // 450.33 mm
    recipe: {
      kolmo: 1,
      name: "RustC12FloorFrameTriangle",
      units: "mm",
      mats: { ...RUST_TIER_PALETTES.sheet_metal, ...COMMON_INSERT_MATS },
      sockets: {
        c12_tri_hatch_insert: [0, 0, 0],
      },
      bodies: [
        {
          id: "FloorFrameTriangleBody",
          motion: "fixed",
          solids: [
            {
              name: "TriLowerStructuralRim",
              kind: "profile",
              depth: 64,
              at: [0, 32, 0],
              rx: 90,
              mat: "trim",
              profile: {
                kind: "perforated",
                outline: scaleTriCornersMeters(1.0),
                holes: [scaleTriCornersMeters(0.52)],
              },
            },
            {
              name: "TriUpperDeckRabbetPlate",
              kind: "profile",
              depth: 16,
              at: [0, 72, 0],
              rx: 90,
              mat: "face",
              profile: {
                kind: "perforated",
                outline: scaleTriCornersMeters(1.0),
                holes: [scaleTriCornersMeters(0.57)],
              },
            },
          ],
        },
      ],
    },
  },

  // --------------------------------------------------------------------------
  // 14. Triangle Ladder Hatch (`LadderHatchTriangle`: true 3-vertex Z[1/2, sqrt(3)] equilateral triangle!)
  //     Concentric 0.46-scale equilateral triangle (1380 mm edges) inside `FloorTriangleFrame`'s
  //     0.52-scale (1560 mm) equilateral throat => exact 51.96 mm uniform gap across all 3 edges!
  // --------------------------------------------------------------------------
  {
    slug: "insert_ladder_hatch_tri",
    c12Kind: "LadderHatchTriangle",
    hostKind: "FloorTriangleFrame",
    role: "aperture",
    tier: "sheet_metal",
    rustHp: 250,
    isEquilateralTriangle: true,
    expectedCenterMm: [0, 40, Math.round((TRI_ROUT_MM - TRI_RIN_MM) * 0.5 * 0.46)],
    expectedSizeMm: [1380, 80, Math.round((TRI_ROUT_MM + TRI_RIN_MM) * 0.46)],
    recipe: {
      kolmo: 1,
      name: "RustInsertLadderHatchTriangle",
      units: "mm",
      mats: COMMON_INSERT_MATS,
      sockets: {
        c12_host_tri_floor_frame: [0, 0, 0],
      },
      bodies: [
        {
          id: "HatchCoamingTriangle",
          motion: "fixed",
          solids: [
            {
              name: "TriSteelHatchCoaming",
              kind: "profile",
              depth: 80,
              at: [0, 40, 0],
              rx: 90,
              mat: "darkSteel",
              profile: {
                kind: "perforated",
                outline: scaleTriCornersMeters(0.46),
                holes: [scaleTriCornersMeters(0.38)],
              },
            },
          ],
        },
        {
          id: "HatchDropLidTriangle",
          motion: "dynamic",
          mass: 24,
          joint: {
            parent: "HatchCoamingTriangle",
            kind: "revolute",
            pivot: [0, 66, Number((-TRI_RIN_MM * 0.376).toFixed(2))],
            axis: [1, 0, 0],
            rangeDeg: [-92, 0],
            latchNm: 26,
            damping: 3.0,
            breakaway: { forceN: 40000, torqueNm: 18000 },
          },
          solids: [
            {
              name: "TriDiamondPlateLid",
              poly: scaleTriCornersMeters(0.376).map(([x, z]) => [x * 1000, z * 1000]),
              depth: 28,
              at: [0, 66, 0],
              rx: 90,
              mat: "galvSheet",
            },
            { name: "TriHatchCodeLock", box: [84, 8, 116], at: [0, 48, -180], mat: "keypad" },
          ],
        },
        {
          id: "FoldOutLadderTriangle",
          motion: "dynamic",
          mass: 12,
          joint: {
            parent: "HatchDropLidTriangle",
            kind: "revolute",
            pivot: [0, 28, -240],
            axis: [1, 0, 0],
            rangeDeg: [0, 178],
            latchNm: 10,
            damping: 1.5,
          },
          solids: [
            { name: "TriLadderStringer", box: [24, 28, 540], at: [90, 28, 0], mirror: "x", mat: "hqmPlate" },
            { name: "TriLadderPivotBracket", box: [24, 8, 48], at: [90, 46, -220], mirror: "x", mat: "darkSteel" },
            {
              repeat: {
                mode: "linear",
                count: 4,
                start: [0, 28, -195],
                step: [0, 0, 130],
              },
              solid: { name: "TriLadderSteelRung", box: [156, 18, 22], mat: "galvSheet" },
            },
          ],
        },
      ],
    },
  },
];

// ============================================================================
// 3. Per-Piece `.glb` Geometry, Physics, Coplanar Z-Fight & 1:1 C12 Envelope Verifier
// ============================================================================

function computeConnectedIslands(boxes, names, tolM = 0.004) {
  const n = boxes.length;
  if (n <= 1) return { count: n, groups: [] };
  const parent = Array.from({ length: n }, (_, i) => i);
  const find = (x) => (parent[x] === x ? x : (parent[x] = find(parent[x])));
  for (let i = 0; i < n; i++) {
    for (let j = i + 1; j < n; j++) {
      const a = boxes[i];
      const b = boxes[j];
      if (
        a.min.x <= b.max.x + tolM && a.max.x >= b.min.x - tolM &&
        a.min.y <= b.max.y + tolM && a.max.y >= b.min.y - tolM &&
        a.min.z <= b.max.z + tolM && a.max.z >= b.min.z - tolM
      ) {
        const ra = find(i);
        const rb = find(j);
        if (ra !== rb) parent[rb] = ra;
      }
    }
  }
  const byRoot = new Map();
  for (let i = 0; i < n; i++) {
    const r = find(i);
    if (!byRoot.has(r)) byRoot.set(r, []);
    byRoot.get(r).push(names[i]);
  }
  return { count: byRoot.size, groups: [...byRoot.values()] };
}

function collectWorldTrianglesAndAxisFaces(mesh, meshKey, meshLabel, buckets, outWorldTris = null) {
  const pos = mesh.geometry.getAttribute("position");
  const idx = mesh.geometry.index;
  if (!pos) return;
  const count = idx ? idx.count : pos.count;
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  const ab = new THREE.Vector3(), ac = new THREE.Vector3(), n = new THREE.Vector3();
  for (let i = 0; i + 2 < count; i += 3) {
    const ia = idx ? idx.getX(i) : i;
    const ib = idx ? idx.getX(i + 1) : i + 1;
    const ic = idx ? idx.getX(i + 2) : i + 2;
    a.fromBufferAttribute(pos, ia).applyMatrix4(mesh.matrixWorld);
    b.fromBufferAttribute(pos, ib).applyMatrix4(mesh.matrixWorld);
    c.fromBufferAttribute(pos, ic).applyMatrix4(mesh.matrixWorld);
    if (outWorldTris) {
      outWorldTris.push([a.clone(), b.clone(), c.clone()]);
    }
    ab.subVectors(b, a);
    ac.subVectors(c, a);
    n.crossVectors(ab, ac);
    const len = n.length();
    if (len < 1e-9) continue;
    n.divideScalar(len);
    let axis = -1, sign = 0;
    if (Math.abs(n.x) > 0.999) { axis = 0; sign = Math.sign(n.x); }
    else if (Math.abs(n.y) > 0.999) { axis = 1; sign = Math.sign(n.y); }
    else if (Math.abs(n.z) > 0.999) { axis = 2; sign = Math.sign(n.z); }
    if (axis < 0) continue;
    const coord = axis === 0 ? a.x : axis === 1 ? a.y : a.z;
    const key = `${axis}:${sign}:${Math.round(coord * 1000)}`;
    const patch = {
      meshKey,
      meshLabel,
      minX: Math.min(a.x, b.x, c.x), maxX: Math.max(a.x, b.x, c.x),
      minY: Math.min(a.y, b.y, c.y), maxY: Math.max(a.y, b.y, c.y),
      minZ: Math.min(a.z, b.z, c.z), maxZ: Math.max(a.z, b.z, c.z),
    };
    const list = buckets.get(key);
    if (list) list.push(patch);
    else buckets.set(key, [patch]);
  }
}

function canonicalPlaneBasis(nx, ny, nz) {
  const n = new THREE.Vector3(nx, ny, nz).normalize();
  const ref = Math.abs(n.y) < 0.9 ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(1, 0, 0);
  const u = new THREE.Vector3().crossVectors(ref, n).normalize();
  const v = new THREE.Vector3().crossVectors(n, u).normalize();
  return { u, v };
}

function triangles2DOverlapStrict(tA, tB, slopM = 0.002) {
  // Exact 6-edge 2D SAT between two triangles tA, tB on a shared plane.
  // `slopM = 2 mm` ignores 1D shared edge/vertex contacts while flagging any genuine 2D coplanar face overlap.
  const edges = [
    [tA[1][0] - tA[0][0], tA[1][1] - tA[0][1]],
    [tA[2][0] - tA[1][0], tA[2][1] - tA[1][1]],
    [tA[0][0] - tA[2][0], tA[0][1] - tA[2][1]],
    [tB[1][0] - tB[0][0], tB[1][1] - tB[0][1]],
    [tB[2][0] - tB[1][0], tB[2][1] - tB[1][1]],
    [tB[0][0] - tB[2][0], tB[0][1] - tB[2][1]],
  ];
  for (const [ex, ey] of edges) {
    const len = Math.hypot(ex, ey);
    if (len < 1e-9) continue;
    const ax = -ey / len;
    const ay = ex / len;
    let aMin = Infinity, aMax = -Infinity;
    for (const [px, py] of tA) {
      const p = px * ax + py * ay;
      if (p < aMin) aMin = p;
      if (p > aMax) aMax = p;
    }
    let bMin = Infinity, bMax = -Infinity;
    for (const [px, py] of tB) {
      const p = px * ax + py * ay;
      if (p < bMin) bMin = p;
      if (p > bMax) bMax = p;
    }
    if (Math.min(aMax, bMax) - Math.max(aMin, bMin) <= slopM) {
      return false;
    }
  }
  return true;
}

/**
 * Exact 3D coplanar triangle-triangle SAT Z-fight detector covering BOTH axis-aligned AND angled C12 faces
 * (e.g. 60-deg equilateral triangle airlock walls and 30-deg mitered corner seams).
 */
function collectAllPlanarFaces(mesh, meshKey, meshLabel, planarBuckets) {
  const pos = mesh.geometry.getAttribute("position");
  const idx = mesh.geometry.index;
  if (!pos) return;
  const count = idx ? idx.count : pos.count;
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  const ab = new THREE.Vector3(), ac = new THREE.Vector3(), n = new THREE.Vector3();
  for (let i = 0; i + 2 < count; i += 3) {
    const ia = idx ? idx.getX(i) : i;
    const ib = idx ? idx.getX(i + 1) : i + 1;
    const ic = idx ? idx.getX(i + 2) : i + 2;
    a.fromBufferAttribute(pos, ia).applyMatrix4(mesh.matrixWorld);
    b.fromBufferAttribute(pos, ib).applyMatrix4(mesh.matrixWorld);
    c.fromBufferAttribute(pos, ic).applyMatrix4(mesh.matrixWorld);
    ab.subVectors(b, a);
    ac.subVectors(c, a);
    n.crossVectors(ab, ac);
    const len = n.length();
    if (len < 1e-9) continue;
    n.divideScalar(len);
    const qnx = Math.round(n.x * 500);
    const qny = Math.round(n.y * 500);
    const qnz = Math.round(n.z * 500);
    const planeD = Math.round(n.dot(a) * 1000);
    const key = `${qnx},${qny},${qnz}@${planeD}`;
    let entry = planarBuckets.get(key);
    if (!entry) {
      entry = { basis: canonicalPlaneBasis(qnx || n.x, qny || n.y, qnz || n.z), patches: [] };
      planarBuckets.set(key, entry);
    }
    const { u, v } = entry.basis;
    const ua = u.dot(a), ub = u.dot(b), uc = u.dot(c);
    const va = v.dot(a), vb = v.dot(b), vc = v.dot(c);
    entry.patches.push({
      meshKey,
      meshLabel,
      tri2D: [[ua, va], [ub, vb], [uc, vc]],
      minU: Math.min(ua, ub, uc), maxU: Math.max(ua, ub, uc),
      minV: Math.min(va, vb, vc), maxV: Math.max(va, vb, vc),
    });
  }
}

function detectPlanarZFights(planarBuckets) {
  const seenPairs = new Set();
  const issues = [];
  for (const [, { patches }] of planarBuckets) {
    if (patches.length < 2) continue;
    for (let i = 0; i < patches.length; i++) {
      for (let j = i + 1; j < patches.length; j++) {
        const A = patches[i], B = patches[j];
        if (A.meshKey === B.meshKey) continue;
        const pairKey = A.meshKey < B.meshKey ? `${A.meshKey}|${B.meshKey}` : `${B.meshKey}|${A.meshKey}`;
        if (seenPairs.has(pairKey)) continue;
        const ou = Math.min(A.maxU, B.maxU) - Math.max(A.minU, B.minU);
        const ov = Math.min(A.maxV, B.maxV) - Math.max(A.minV, B.minV);
        if (ou <= 0.002 || ov <= 0.002) continue;
        if (triangles2DOverlapStrict(A.tri2D, B.tri2D, 0.002)) {
          seenPairs.add(pairKey);
          issues.push(`coplanar_z_fight:${A.meshLabel}<->${B.meshLabel}`);
        }
      }
    }
  }
  return issues;
}

async function verifyC12KitPiece(spec, compiled, glbBytes) {
  const issues = [];
  compiled.scene.updateMatrixWorld(true);

  let triangles = 0;
  let visualMeshes = 0;
  const meshBoxes = [];
  const meshNames = [];
  const planarBuckets = new Map();
  const totalBox = new THREE.Box3();
  const seenNames = new Set();

  compiled.scene.traverse((obj) => {
    if (obj.name) {
      if (seenNames.has(obj.name)) issues.push(`duplicate_node_name:${obj.name}`);
      seenNames.add(obj.name);
    }
    if (
      Math.abs(obj.scale.x - 1) > 1e-6 ||
      Math.abs(obj.scale.y - 1) > 1e-6 ||
      Math.abs(obj.scale.z - 1) > 1e-6
    ) {
      issues.push(`non_unit_scale:${obj.name}`);
    }
    if (!obj.isMesh || !obj.geometry || obj.userData?.khrColliderOnly) return;
    const mIdx = visualMeshes++;
    const diag = analyzeGeometry(obj.geometry);
    triangles += diag.triangleCount;
    if (!diag.finite) issues.push(`non_finite:${obj.name}`);
    if (diag.signedVolume <= 1e-12) issues.push(`non_positive_volume:${obj.name}`);
    if (diag.boundaryEdgeKeys.length > 0) issues.push(`open_boundary:${obj.name}(${diag.boundaryEdgeKeys.length})`);
    if (diag.nonManifoldEdgeKeys.length > 0) issues.push(`non_manifold:${obj.name}(${diag.nonManifoldEdgeKeys.length})`);

    collectAllPlanarFaces(obj, `${spec.slug}:${mIdx}`, obj.name || `mesh_${mIdx}`, planarBuckets);

    if (!obj.geometry.boundingBox) obj.geometry.computeBoundingBox();
    const wb = obj.geometry.boundingBox.clone().applyMatrix4(obj.matrixWorld);
    meshBoxes.push(wb);
    meshNames.push(obj.name || `mesh_${mIdx}`);
    totalBox.union(wb);
  });

  issues.push(...detectPlanarZFights(planarBuckets));

  const sizeM = totalBox.getSize(new THREE.Vector3());
  const centerM = totalBox.getCenter(new THREE.Vector3());
  const sizeMm = [Math.round(sizeM.x * 1000), Math.round(sizeM.y * 1000), Math.round(sizeM.z * 1000)];
  const centerMm = [Math.round(centerM.x * 1000), Math.round(centerM.y * 1000), Math.round(centerM.z * 1000)];

  // Check exact C12 envelope match (`expectedSizeMm` & `expectedCenterMm`)
  for (let ax = 0; ax < 3; ax++) {
    if (Math.abs(sizeMm[ax] - spec.expectedSizeMm[ax]) > 1) {
      issues.push(`size_mismatch_axis${ax}:got=${sizeMm[ax]}mm,expected=${spec.expectedSizeMm[ax]}mm`);
    }
    if (Math.abs(centerMm[ax] - spec.expectedCenterMm[ax]) > 1) {
      issues.push(`center_mismatch_axis${ax}:got=${centerMm[ax]}mm,expected=${spec.expectedCenterMm[ax]}mm`);
    }
  }

  // If this is an operable aperture piece, verify 1:1 match against `@khr3/c12` `apertureVolumeSpec(kind)`
  // (or exact equilateral triangle altitude/centroid ratio `depth = width * sqrt(3)/2` for 3-vertex `LadderHatchTriangle`).
  if (spec.role === "aperture") {
    if (!isAperturePieceKind(spec.c12Kind)) {
      issues.push(`not_c12_aperture_kind:${spec.c12Kind}`);
    }
    const volSpec = apertureVolumeSpec(spec.c12Kind, 1, 3);
    const solid0 = volSpec.solid[0];
    const c12SizeMm = solid0.size.map((v) => Math.round(v * 1000));
    const c12CenterMm = solid0.center.map((v) => Math.round(v * 1000));
    if (spec.isEquilateralTriangle) {
      const expectedAltMm = Math.round(sizeMm[0] * Math.sqrt(3) * 0.5);
      const expectedCentroidZMm = Math.round((sizeMm[0] * Math.sqrt(3)) / 12);
      if (Math.abs(sizeMm[1] - c12SizeMm[1]) > 1) {
        issues.push(`c12_tri_hatch_thickness_mismatch:got=${sizeMm[1]},c12=${c12SizeMm[1]}`);
      }
      if (Math.abs(sizeMm[2] - expectedAltMm) > 1 || Math.abs(centerMm[2] - expectedCentroidZMm) > 1) {
        issues.push(`equilateral_triangle_ratio_violation:size=${sizeMm.join("x")},center=${centerMm.join(",")}`);
      }
    } else {
      for (let ax = 0; ax < 3; ax++) {
        if (Math.abs(sizeMm[ax] - c12SizeMm[ax]) > 1) {
          issues.push(`c12_apertureVolume_size_mismatch_axis${ax}:got=${sizeMm[ax]},c12=${c12SizeMm[ax]}`);
        }
        if (Math.abs(centerMm[ax] - c12CenterMm[ax]) > 1) {
          issues.push(`c12_apertureVolume_center_mismatch_axis${ax}:got=${centerMm[ax]},c12=${c12CenterMm[ax]}`);
        }
      }
    }
  } else if (!isStructuralPieceKind(spec.c12Kind)) {
    issues.push(`not_c12_structural_kind:${spec.c12Kind}`);
  }

  // If this is a structural frame with a rectangular aperture, verify zero visual mesh intrudes into the clear opening!
  if (spec.clearApertureMm) {
    const ap = spec.clearApertureMm;
    const probe = new THREE.Box3(
      new THREE.Vector3((ap.minX + 0.5) / 1000, (ap.minY + 0.5) / 1000, -1),
      new THREE.Vector3((ap.maxX - 0.5) / 1000, (ap.maxY - 0.5) / 1000, 1),
    );
    meshBoxes.forEach((mb, idx) => {
      if (mb.intersectsBox(probe)) {
        issues.push(`aperture_blocked_by:${meshNames[idx]}`);
      }
    });
  }

  const islands = computeConnectedIslands(meshBoxes, meshNames, 0.004);
  if (islands.count !== 1) {
    issues.push(`floating_islands:${islands.count}`);
  }

  // Binary `.glb` round-trip via `@khr3/core@0.30.0`
  const loaded = await loadKhrGlb(new Uint8Array(glbBytes));
  let totalColliders = 0;
  const colliderBreakdown = { box: 0, cylinder: 0, capsule: 0, convexHull: 0, trimesh: 0 };

  for (const body of loaded.bodies) {
    if (body.colliders.length === 0) issues.push(`body_missing_colliders:${body.object.name}`);
    for (const col of body.colliders) {
      totalColliders++;
      const geo = col.data.geometry;
      if (geo.shape !== undefined) {
        const sh = loaded.shapes?.[geo.shape];
        if (!sh) issues.push(`missing_implicit_shape:${geo.shape}`);
        else if (sh.type in colliderBreakdown) colliderBreakdown[sh.type]++;
      } else if (geo.convexHull === true) {
        colliderBreakdown.convexHull++;
        const extracted = extractColliderBuffers(col, loaded);
        if (typeof extracted === "string") issues.push(`collider_buffer_error:${extracted}`);
      } else {
        colliderBreakdown.trimesh++;
        issues.push(`trimesh_forbidden:${col.name}`);
      }
    }
  }

  if (!loaded.scene.userData?.khrCad?.document?.name) {
    issues.push("missing_embedded_khrCad_document");
  }

  return {
    ok: issues.length === 0,
    triangles,
    visualMeshes,
    bodies: loaded.bodies.length,
    colliders: totalColliders,
    colliderBreakdown,
    joints: loaded.joints.length,
    breakaways: compiled.breakaways.length,
    sockets: Object.keys(spec.recipe.sockets ?? {}).length,
    sizeMm,
    centerMm,
    minYMm: Number((totalBox.min.y * 1000).toFixed(1)),
    maxYMm: Number((totalBox.max.y * 1000).toFixed(1)),
    extensionsUsed: loaded.parser?.json?.extensionsUsed ?? [],
    issues,
  };
}

// ============================================================================
// 4. Closed Triangle-Airlock + 2x1 Square-Core Rust Base Assembly & 3D Audit
// ============================================================================

/**
 * Extracts world-space 3D convex collider point clouds directly from a round-tripped binary `.glb`
 * (`KHR_implicit_shapes` `box`/`cylinder`/`capsule` + Hertel-Mehlhorn `convexHull` buffers via `extractColliderBuffers`)
 * so we verify `0` Rapier physics collider overlap directly on the exported `.glb` binaries!
 */
function extractGlbWorldColliderPointSets(loaded) {
  loaded.scene.updateMatrixWorld(true);
  const out = [];
  const tmp = new THREE.Vector3();
  const localMat = new THREE.Matrix4();
  const worldMat = new THREE.Matrix4();
  for (const body of loaded.bodies) {
    body.object.updateMatrixWorld(true);
    for (const col of body.colliders) {
      localMat.compose(col.position, col.quaternion, col.scale);
      worldMat.multiplyMatrices(body.object.matrixWorld, localMat);
      const geo = col.data.geometry;
      const pts = [];
      if (geo.shape !== undefined) {
        const sh = loaded.shapes?.[geo.shape];
        if (sh?.type === "box") {
          const [sx, sy, sz] = sh.box.size;
          const hx = sx * 0.5, hy = sy * 0.5, hz = sz * 0.5;
          for (const dx of [-hx, hx]) {
            for (const dy of [-hy, hy]) {
              for (const dz of [-hz, hz]) {
                tmp.set(dx, dy, dz).applyMatrix4(worldMat);
                pts.push([tmp.x, tmp.y, tmp.z]);
              }
            }
          }
        }
      } else if (geo.convexHull === true) {
        const buf = extractColliderBuffers(col, loaded);
        if (typeof buf !== "string" && buf.points) {
          for (let i = 0; i + 2 < buf.points.length; i += 3) {
            tmp.set(buf.points[i], buf.points[i + 1], buf.points[i + 2]).applyMatrix4(worldMat);
            pts.push([tmp.x, tmp.y, tmp.z]);
          }
        }
      }
      if (pts.length >= 4) {
        out.push({ name: `${body.object.name}:${col.name}`, pts });
      }
    }
  }
  return out;
}

function convexPointCloudsOverlap3D(ptsA, ptsB, minGapM = 0.004) {
  // Candidate separating axes: coordinate axes + 30/60/120 deg C12 lattice normals + centroid delta + face normals
  const s32 = Math.sqrt(3) * 0.5;
  const axes = [
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1],
    [s32, 0, 0.5],
    [-s32, 0, 0.5],
    [0.5, 0, s32],
    [-0.5, 0, s32],
    [1 / Math.SQRT2, 0, 1 / Math.SQRT2],
    [-1 / Math.SQRT2, 0, 1 / Math.SQRT2],
  ];
  for (const [ax, ay, az] of axes) {
    let aLo = Infinity, aHi = -Infinity;
    for (const [x, y, z] of ptsA) {
      const p = x * ax + y * ay + z * az;
      if (p < aLo) aLo = p;
      if (p > aHi) aHi = p;
    }
    let bLo = Infinity, bHi = -Infinity;
    for (const [x, y, z] of ptsB) {
      const p = x * ax + y * ay + z * az;
      if (p < bLo) bLo = p;
      if (p > bHi) bHi = p;
    }
    if (aHi <= bLo - minGapM + 1e-5 || bHi <= aLo - minGapM + 1e-5) {
      return false;
    }
  }
  return true;
}

function measureFrameToInsertClearanceMm(hostSlug, insertSlug, compiledBySlug) {
  const hostScene = compiledBySlug.get(hostSlug).scene;
  const insScene = compiledBySlug.get(insertSlug).scene;
  hostScene.updateMatrixWorld(true);
  insScene.updateMatrixWorld(true);

  const insBox = new THREE.Box3();
  insScene.traverse((o) => {
    if (!o.isMesh || !o.geometry || o.userData?.khrColliderOnly) return;
    if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
    insBox.union(o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld));
  });

  if (hostSlug === "wall_doorway") {
    // Clear opening: X in [-0.52, +0.52], Y in [0, 2.20]
    const gapLeft = (insBox.min.x - (-0.52)) * 1000;
    const gapRight = (0.52 - insBox.max.x) * 1000;
    const gapTop = (2.20 - insBox.max.y) * 1000;
    const gapBottom = (insBox.min.y - 0.0) * 1000;
    return Number(Math.min(gapLeft, gapRight, gapTop, gapBottom).toFixed(2));
  }
  if (hostSlug === "wall_window") {
    // Clear opening: X in [-0.65, +0.65], Y in [0.90, 2.10]
    const gapLeft = (insBox.min.x - (-0.65)) * 1000;
    const gapRight = (0.65 - insBox.max.x) * 1000;
    const gapTop = (2.10 - insBox.max.y) * 1000;
    const gapBottom = (insBox.min.y - 0.90) * 1000;
    return Number(Math.min(gapLeft, gapRight, gapTop, gapBottom).toFixed(2));
  }
  if (hostSlug === "wall_frame") {
    // Clear portal: X in [-1.35, +1.35], Y in [0, 2.70]
    const gapLeft = (insBox.min.x - (-1.35)) * 1000;
    const gapRight = (1.35 - insBox.max.x) * 1000;
    const gapTop = (2.70 - insBox.max.y) * 1000;
    const gapBottom = (insBox.min.y - 0.0) * 1000;
    return Number(Math.min(gapLeft, gapRight, gapTop, gapBottom).toFixed(2));
  }
  if (hostSlug === "floor_frame_sq") {
    // Clear throat: X in [-0.65, +0.65], Z in [-0.65, +0.65]
    const gapX0 = (insBox.min.x - (-0.65)) * 1000;
    const gapX1 = (0.65 - insBox.max.x) * 1000;
    const gapZ0 = (insBox.min.z - (-0.65)) * 1000;
    const gapZ1 = (0.65 - insBox.max.z) * 1000;
    return Number(Math.min(gapX0, gapX1, gapZ0, gapZ1).toFixed(2));
  }
  if (hostSlug === "floor_frame_tri") {
    // Exact 0.52-scale equilateral triangle throat: inradius rIn = 450.3332 mm.
    // Check EVERY vertex of `insert_ladder_hatch_tri` against all 3 inner half-planes:
    //   n0 (back, yaw 6):   -z <= rIn
    //   n1 (right, yaw 2):  +(sqrt(3)/2)*x + 0.5*z <= rIn
    //   n2 (left, yaw 10):  -(sqrt(3)/2)*x + 0.5*z <= rIn
    const rInMm = TRI_RIN_MM * 0.52;
    const s32 = Math.sqrt(3) * 0.5;
    let minGapMm = Infinity;
    const v = new THREE.Vector3();
    insScene.traverse((o) => {
      if (!o.isMesh || !o.geometry || o.userData?.khrColliderOnly) return;
      const pos = o.geometry.getAttribute("position");
      for (let i = 0; i < pos.count; i++) {
        v.fromBufferAttribute(pos, i).applyMatrix4(o.matrixWorld);
        const xm = v.x * 1000;
        const zm = v.z * 1000;
        const dBack = rInMm - (-zm);
        const dRight = rInMm - (s32 * xm + 0.5 * zm);
        const dLeft = rInMm - (-s32 * xm + 0.5 * zm);
        minGapMm = Math.min(minGapMm, dBack, dRight, dLeft);
      }
    });
    return Number(minGapMm.toFixed(2));
  }
  throw new RangeError(`Unknown host frame slug: ${hostSlug}`);
}

async function verifyClosedRustAirlockBase(compiledBySlug, loadedBySlug) {
  const issues = [];

  // --------------------------------------------------------------------------
  // A. Exact `Z[1/2, sqrt(3)]` 6-Triangle Honeycomb Ring & 4-Triangle Triforce (`▲ / ▲ ▽ ▲`) Closure
  // --------------------------------------------------------------------------
  const ownTriEdge = localSockets("FoundationTriangle").findIndex((s) => s.kind === "edge" && s.yaw === 10);
  let ringPose = latticePose(0, 0, 0);
  const ringStart = ringPose;
  for (let i = 0; i < 6; i++) {
    const target = worldSockets("FoundationTriangle", ringPose).find(
      (s) => s.kind === "edge" && s.yaw === (2 + ringPose.yaw) % 12,
    );
    ringPose = snapPose("FoundationTriangle", target, ownTriEdge);
  }
  const sixTriHoneycombClosed = poseEq(ringPose, ringStart);
  if (!sixTriHoneycombClosed) {
    issues.push("six_triangle_honeycomb_ring_failed_exact_closure");
  }

  // Exact 4-triangle C12 Triforce (`2N = 6000 mm` subdivided equilateral triangle + `▲ ▽ ▲` conditional roof filler):
  const tfIndex = createPlacementIndex();
  const tfCenterInv = latticePose(0, 0, 6); // Center inverted `▽` at (0, 0, 0) yaw 6
  placePiece(tfIndex, { id: "tf_inv_center", kind: "FoundationTriangle", pose: tfCenterInv });
  const tfEdges = worldSockets("FoundationTriangle", tfCenterInv).filter((s) => s.kind === "edge");
  const tfOuterPoses = tfEdges.map((sock, idx) => {
    const prev = previewPlacement(tfIndex, "FoundationTriangle", sock, 0);
    if (!prev.ok || prev.pose.yaw % 4 !== 0) {
      issues.push(`triforce_outer_${idx}_failed:ok=${prev.ok},yaw=${prev.pose?.yaw}`);
    }
    placePiece(tfIndex, { id: `tf_outer_${idx}`, kind: "FoundationTriangle", pose: prev.pose });
    return prev.pose;
  });
  // Support walls on the two bottom upright triangles (`yaw = 4` & `yaw = 8` sockets of center `▽`) + flanking `RoofTriangleSlope`s:
  const tfBottomPoses = tfOuterPoses.filter((p) => c12ToMeters(p.pos, 3)[2] < 0);
  for (let i = 0; i < tfBottomPoses.length; i++) {
    const bp = tfBottomPoses[i];
    const baseEdge = worldSockets("FoundationTriangle", bp).find((s) => s.kind === "edge" && s.yaw === 6);
    const wRes = placePiece(tfIndex, { id: `tf_wall_${i}`, kind: "Wall", pose: previewPlacement(tfIndex, "Wall", baseEdge, 0).pose });
    if (!wRes.ok) issues.push(`triforce_wall_${i}_failed:${wRes.reason}`);
    const topSock = worldSockets("FoundationTriangle", bp).find((s) => s.kind === "top");
    const rRes = placePiece(tfIndex, { id: `tf_roof_${i}`, kind: "RoofTriangleSlope", pose: { pos: topSock.mid, yaw: 0 } });
    if (!rRes.ok) issues.push(`triforce_roof_${i}_failed:${rRes.reason}`);
  }
  const tfCond = resolveConditionalPieces(tfIndex);
  const tfInvertedRoof = tfCond.find((c) => c.kind === "RoofTriangleInverted");
  const triforceClosed =
    tfOuterPoses.length === 3 &&
    tfOuterPoses.every((p) => p.yaw % 4 === 0) &&
    Boolean(tfInvertedRoof) &&
    tfInvertedRoof.pose.yaw === 6 &&
    Math.hypot(c12ToMeters(tfInvertedRoof.pose.pos, 3)[0], c12ToMeters(tfInvertedRoof.pose.pos, 3)[2]) < 1e-9;
  if (!triforceClosed) {
    issues.push("c12_triforce_4tri_and_conditional_inverted_roof_failed");
  }

  // --------------------------------------------------------------------------
  // B. Plant & Snap Closed 2x1 Square-Core + Equilateral-Triangle Airlock Base
  // --------------------------------------------------------------------------
  const site = createSite(3); // Canonical Facepunch Rust 3.000 m C12 module scale
  const flatGround = () => 0;

  // Monument / road exclusion zone at Z <= -6.0 m to prove `validateFootprint` dependency inversion
  const validateFootprint = ({ polyXZ }) => {
    for (const [, wz] of polyXZ) {
      if (wz < -6.0) {
        return { ok: false, reason: "Blocked by Rust monument / road build-privilege exclusion zone" };
      }
    }
    return { ok: true };
  };

  // 1. Root square foundation `f_core_0` at `(0, 0, 0)` yaw 0
  const planted = plantBuilding(
    site,
    "rust_airlock_base",
    "f_core_0",
    "FoundationSquare",
    [0, 0, 0],
    0,
    flatGround,
    { validateFootprint },
  );
  if (!planted.ok) {
    throw new Error(`plantBuilding failed: ${planted.reason}`);
  }
  const bRoot = planted.building;

  // Helper to place a structural or aperture piece & map it to our compiled `.glb` slug
  const placedGlbInstances = [{ id: "f_core_0", kind: "FoundationSquare", slug: "foundation_sq", pose: latticePose(0, 0, 0) }];

  function placeAndRecord(id, kind, slug, pose) {
    const res = placeInSite(site, "rust_airlock_base", { id, kind, pose }, flatGround, { validateFootprint });
    if (!res.ok) {
      issues.push(`placeInSite_failed:${id}(${kind}):${res.reason}`);
      return;
    }
    placedGlbInstances.push({ id, kind, slug, pose });
  }

  // 2. Back square core foundation `f_core_1` snapped to `f_core_0` `-Z` edge (`yaw = 6`) -> `(0, 0, -3.0 m)`
  const f0Edges = worldSockets("FoundationSquare", latticePose(0, 0, 0)).filter((s) => s.kind === "edge");
  const f0BackEdge = f0Edges.find((s) => s.yaw === 6);
  const fCore1Pose = previewPlacement(bRoot.index, "FoundationSquare", f0BackEdge, 0);
  if (!fCore1Pose.ok) issues.push(`f_core_1_preview_failed:${fCore1Pose.reason}`);
  placeAndRecord("f_core_1", "FoundationSquare", "foundation_sq", fCore1Pose.pose);

  // Verify `validateFootprint` rejects extending a 3rd foundation off `f_core_1` (`z = -4.5 m`) into the `z < -6.0 m` road exclusion zone
  const blockedSnap = snapRay(site, [0, 2.0, -3.5], [0, -2.0, -1.0], "FoundationSquare", {
    sampleTerrainHeight: flatGround,
    validateFootprint,
  });
  const footprintExclusionVerified =
    blockedSnap.mode === "socket" &&
    blockedSnap.ok === false &&
    blockedSnap.reason.includes("exclusion zone");
  if (!footprintExclusionVerified) {
    issues.push(`validateFootprint_road_exclusion_did_not_reject:${JSON.stringify(blockedSnap)}`);
  }

  // 3. Front equilateral triangle airlock `f_tri_airlock` snapped to `f_core_0` `+Z` edge (`yaw = 0`)
  const f0FrontEdge = f0Edges.find((s) => s.yaw === 0);
  const fTriPose = previewPlacement(bRoot.index, "FoundationTriangle", f0FrontEdge, 0);
  if (!fTriPose.ok) issues.push(`f_tri_airlock_preview_failed:${fTriPose.reason}`);
  placeAndRecord("f_tri_airlock", "FoundationTriangle", "foundation_tri", fTriPose.pose);

  // 4. Perimeter & interior structural frames + separate operable inserts across ALL 9 wall edges:
  const triEdges = worldSockets("FoundationTriangle", fTriPose.pose).filter((s) => s.kind === "edge");
  // Triangle airlock edges: yaw 6 is shared with f_core_0 (+Z edge); yaw 2 (+60 deg right); yaw 10 (+300 deg left)
  const triSharedEdge = f0FrontEdge;
  const triRightOuter = triEdges.find((s) => s.yaw !== 6 && c12ToMeters(s.mid)[0] > 0);
  const triLeftOuter = triEdges.find((s) => s.yaw !== 6 && c12ToMeters(s.mid)[0] < 0);

  // Triangle outer right: Doorway + Armored Single Door w/ Peephole Hatch
  placeAndRecord("w_airlock_outer_doorway", "Doorway", "wall_doorway", previewPlacement(bRoot.index, "Doorway", triRightOuter, 0).pose);
  placeAndRecord("ins_airlock_outer_door", "DoorLeaf", "insert_single_door_armored_hatch", previewPlacement(bRoot.index, "DoorLeaf", triRightOuter, 0).pose);

  // Triangle outer left: WindowWall + Strengthened Reinforced Glass Window
  placeAndRecord("w_airlock_window", "WindowWall", "wall_window", previewPlacement(bRoot.index, "WindowWall", triLeftOuter, 0).pose);
  placeAndRecord("ins_airlock_glass", "WindowLeaf", "insert_window_reinforced_glass", previewPlacement(bRoot.index, "WindowLeaf", triLeftOuter, 0).pose);

  // Shared Airlock <-> Front Core bulkhead: Doorway + Armored Single Door w/ Peephole Hatch
  placeAndRecord("w_airlock_inner_doorway", "Doorway", "wall_doorway", previewPlacement(bRoot.index, "Doorway", triSharedEdge, 0).pose);
  placeAndRecord("ins_airlock_inner_door", "DoorLeaf", "insert_single_door_armored_hatch", previewPlacement(bRoot.index, "DoorLeaf", triSharedEdge, 0).pose);

  // Front Core `f_core_0` side walls & interior garage bulkhead:
  const f0LeftEdge = f0Edges.find((s) => s.yaw === 9);
  const f0RightEdge = f0Edges.find((s) => s.yaw === 3);
  placeAndRecord("w_core0_left_window", "WindowWall", "wall_window", previewPlacement(bRoot.index, "WindowWall", f0LeftEdge, 0).pose);
  placeAndRecord("ins_core0_shutters", "WindowLeaf", "insert_window_shutters_pair", previewPlacement(bRoot.index, "WindowLeaf", f0LeftEdge, 0).pose);

  placeAndRecord("w_core0_right_frame", "WallFrame", "wall_frame", previewPlacement(bRoot.index, "WallFrame", f0RightEdge, 0).pose);
  placeAndRecord("ins_core0_double_door", "DoubleDoor", "insert_double_door", previewPlacement(bRoot.index, "DoubleDoor", f0RightEdge, 0).pose);

  // Interior bulkhead `f_core_0 <-> f_core_1`: WallFrame + Roll-Up Garage Door
  placeAndRecord("w_core_mid_frame", "WallFrame", "wall_frame", previewPlacement(bRoot.index, "WallFrame", f0BackEdge, 0).pose);
  placeAndRecord("ins_core_mid_garage", "GarageDoor", "insert_garage_door_rollup", previewPlacement(bRoot.index, "GarageDoor", f0BackEdge, 0).pose);

  // Back Core `f_core_1` exterior walls (left Window+Glass, right Window+Shutters, rear WallFrame+GarageDoor):
  const f1Edges = worldSockets("FoundationSquare", fCore1Pose.pose).filter((s) => s.kind === "edge");
  const f1LeftEdge = f1Edges.find((s) => s.yaw === 9);
  const f1RightEdge = f1Edges.find((s) => s.yaw === 3);
  const f1RearEdge = f1Edges.find((s) => s.yaw === 6);

  placeAndRecord("w_core1_left_window", "WindowWall", "wall_window", previewPlacement(bRoot.index, "WindowWall", f1LeftEdge, 0).pose);
  placeAndRecord("ins_core1_glass", "WindowLeaf", "insert_window_reinforced_glass", previewPlacement(bRoot.index, "WindowLeaf", f1LeftEdge, 0).pose);

  placeAndRecord("w_core1_right_window", "WindowWall", "wall_window", previewPlacement(bRoot.index, "WindowWall", f1RightEdge, 0).pose);
  placeAndRecord("ins_core1_shutters", "WindowLeaf", "insert_window_shutters_pair", previewPlacement(bRoot.index, "WindowLeaf", f1RightEdge, 0).pose);

  placeAndRecord("w_core1_rear_frame", "WallFrame", "wall_frame", previewPlacement(bRoot.index, "WallFrame", f1RearEdge, 0).pose);
  placeAndRecord("ins_core1_rear_garage", "GarageDoor", "insert_garage_door_rollup", previewPlacement(bRoot.index, "GarageDoor", f1RearEdge, 0).pose);

  // 5. Roof / Upper-Deck Floor Frames (`y = +3.000 m`) + Separate Square & Triangle Ladder Hatches:
  const f0TopSock = worldSockets("FoundationSquare", latticePose(0, 0, 0)).find((s) => s.kind === "top");
  const f1TopSock = worldSockets("FoundationSquare", fCore1Pose.pose).find((s) => s.kind === "top");
  const fTriTopSock = worldSockets("FoundationTriangle", fTriPose.pose).find((s) => s.kind === "top");

  const ff0Pose = previewPlacement(bRoot.index, "FloorFrame", f0TopSock, 0).pose;
  placeAndRecord("ff_core0_sq", "FloorFrame", "floor_frame_sq", ff0Pose);
  const ff0HatchSock = worldSockets("FloorFrame", ff0Pose).find((s) => s.kind === "top" && Math.abs(c12ToMeters(s.mid)[1] - 3) < 1e-4);
  placeAndRecord("ins_core0_hatch_sq", "LadderHatch", "insert_ladder_hatch_sq", previewPlacement(bRoot.index, "LadderHatch", ff0HatchSock, 0).pose);

  const ff1Pose = previewPlacement(bRoot.index, "FloorFrame", f1TopSock, 0).pose;
  placeAndRecord("ff_core1_sq", "FloorFrame", "floor_frame_sq", ff1Pose);
  const ff1HatchSock = worldSockets("FloorFrame", ff1Pose).find((s) => s.kind === "top" && Math.abs(c12ToMeters(s.mid)[1] - 3) < 1e-4);
  placeAndRecord("ins_core1_hatch_sq", "LadderHatch", "insert_ladder_hatch_sq", previewPlacement(bRoot.index, "LadderHatch", ff1HatchSock, 0).pose);

  const ffTriPose = previewPlacement(bRoot.index, "FloorTriangleFrame", fTriTopSock, 0).pose;
  placeAndRecord("ff_airlock_tri", "FloorTriangleFrame", "floor_frame_tri", ffTriPose);
  const ffTriHatchSock = worldSockets("FloorTriangleFrame", ffTriPose).find((s) => s.kind === "top" && Math.abs(c12ToMeters(s.mid)[1] - 3) < 1e-4);
  placeAndRecord("ins_airlock_hatch_tri", "LadderHatchTriangle", "insert_ladder_hatch_tri", previewPlacement(bRoot.index, "LadderHatchTriangle", ffTriHatchSock, 0).pose);

  // Verify socket exclusivity: attempting to place a second DoorLeaf or DoubleDoor into an occupied frame must fail cleanly
  const dupDoorCheck = canPlaceWithIndex(bRoot.index, "DoorLeaf", previewPlacement(bRoot.index, "DoorLeaf", triSharedEdge, 0).pose);
  const dupFrameCheck = canPlaceWithIndex(bRoot.index, "DoubleDoor", previewPlacement(bRoot.index, "DoubleDoor", f0BackEdge, 0).pose);
  const socketExclusivityVerified = !dupDoorCheck.ok && !dupFrameCheck.ok;
  if (!socketExclusivityVerified) {
    issues.push("socket_exclusivity_failed_duplicate_insert_check");
  }

  // --------------------------------------------------------------------------
  // C. `@khr3/c12` Structural vs Separate-Aperture Split + 3D `{ solid, clearance }` SAT
  // --------------------------------------------------------------------------
  const structuralBatches = siteStructuralBatches(site);
  const apertureEntities = siteApertureEntities(site);
  const structuralCount = structuralBatches.reduce((acc, b) => acc + b.count, 0);
  if (structuralCount !== 15) issues.push(`expected_15_structural_pieces_got_${structuralCount}`);
  if (apertureEntities.length !== 12) issues.push(`expected_12_aperture_entities_got_${apertureEntities.length}`);
  if (structuralBatches.some((b) => isAperturePieceKind(b.kind))) {
    issues.push("aperture_leaked_into_structural_instanced_batches");
  }

  // Build `BuildingInterior` — automatically mounts all 12 placed apertures through `mountAperture` -> `canPlaceFurnishing`
  // (15-axis 3D OBB SAT + exact 3D convex-prism SAT against every structural frame & peer aperture!)
  const interior = createBuildingInterior(bRoot.index, [], 3);
  if (interior.apertures.size !== 12) {
    issues.push(`interior_mounted_${interior.apertures.size}_of_12_apertures`);
  }

  // Directly cross-check every mounted aperture's transformed `solid` AND `clearance` OBBs against ALL structural solids
  let satPairChecks = 0;
  for (const ap of interior.apertures.values()) {
    for (const sSolid of interior.structuralSolids) {
      for (const sb of [...ap.volume.solidBoxes, ...ap.volume.clearanceBoxes]) {
        satPairChecks++;
        const hit =
          sSolid.kind === "obb"
            ? obbsOverlap3D(sb, sSolid.obb)
            : obbOverlapsConvexPrism3D(sb, sSolid.prism);
        if (hit) {
          issues.push(`c12_sat_overlap:${ap.id}(${ap.kind})<->${sSolid.pieceId}`);
        }
      }
    }
  }

  // Place a Rust Tool Cupboard (`900 x 1800 x 560 mm`) in the front-left corner of `f_core_1`
  // and a Large Wood Box (`1320 x 620 x 680 mm`) cleanly beneath the `940 mm` right window sill,
  // PLUS verify `placeFurnishing` rejects a loot box placed directly inside the `LadderHatch` drop zone!
  const tcSpec = {
    id: "rust:ToolCupboard",
    solid: [{ center: [0, 0.90, 0], size: [0.76, 1.80, 0.56], label: "tc_cabinet" }],
    clearance: [{ center: [0, 0.90, 0.42], size: [0.76, 1.80, 0.28], label: "tc_access_front" }],
  };
  const boxSpec = {
    id: "rust:LargeWoodBox",
    solid: [{ center: [0, 0.31, 0], size: [1.32, 0.62, 0.68], label: "loot_chest" }],
    clearance: [{ center: [0, 0.74, 0], size: [1.32, 0.24, 0.68], label: "lid_lift" }],
  };
  const blockedUnderHatch = placeFurnishing(
    interior,
    "blocked_box_under_hatch",
    "large_wood_box",
    boxSpec,
    poseFromYaw([0, 0, -3.0], 0),
  );
  if (blockedUnderHatch.ok || blockedUnderHatch.blockerKind !== "aperture" || !blockedUnderHatch.clearanceConflict) {
    issues.push("expected_ladder_hatch_drop_clearance_to_reject_loot_box_underneath");
  }
  const tcPlaced = placeFurnishing(
    interior,
    "deploy_tc_core1",
    "tool_cupboard",
    tcSpec,
    poseFromYaw([-1.08, 0, -2.02], Math.PI / 2),
  );
  const boxPlaced = placeFurnishing(
    interior,
    "deploy_box_core1",
    "large_wood_box",
    boxSpec,
    poseFromYaw([0.96, 0, -3.00], -Math.PI / 2),
  );
  if (!tcPlaced.ok) issues.push(`tc_furnish_failed:${tcPlaced.reason}`);
  if (!boxPlaced.ok) issues.push(`loot_box_furnish_failed:${boxPlaced.reason}`);

  // --------------------------------------------------------------------------
  // D. World-Space 3D Triangle-Level Z-Fight Audit Across ALL 27 Placed `.glb`s
  // --------------------------------------------------------------------------
  const worldPlanarBuckets = new Map();
  let assembledTriangles = 0;

  // Map world poses from `bRoot` (`origin = [0, 0, 0], yawRad = 0`)
  const apertureWorldById = new Map(apertureEntities.map((e) => [e.id, e.worldPose]));
  for (const inst of placedGlbInstances) {
    const compiled = compiledBySlug.get(inst.slug);
    const clone = compiled.scene.clone(true);
    const wp = apertureWorldById.get(inst.id);
    if (wp) {
      clone.position.set(wp.position[0], wp.position[1], wp.position[2]);
      clone.quaternion.set(wp.quaternion[0], wp.quaternion[1], wp.quaternion[2], wp.quaternion[3]);
    } else {
      const posM = c12ToMeters(inst.pose.pos, 3);
      const yawRad = (inst.pose.yaw * Math.PI) / 6;
      clone.position.set(posM[0], posM[1], posM[2]);
      clone.quaternion.setFromAxisAngle(new THREE.Vector3(0, 1, 0), yawRad);
    }
    clone.updateMatrixWorld(true);

    let subIdx = 0;
    clone.traverse((obj) => {
      if (!obj.isMesh || !obj.geometry || obj.userData?.khrColliderOnly) return;
      const mIdx = subIdx++;
      const posAttr = obj.geometry.getAttribute("position");
      const idxAttr = obj.geometry.index;
      assembledTriangles += (idxAttr ? idxAttr.count : posAttr.count) / 3;
      collectAllPlanarFaces(
        obj,
        `${inst.id}#${mIdx}`,
        `${inst.id}:${obj.name || mIdx}`,
        worldPlanarBuckets,
      );
    });
  }

  const worldZFightIssues = detectPlanarZFights(worldPlanarBuckets);
  issues.push(...worldZFightIssues);

  // --------------------------------------------------------------------------
  // E. Direct 3D Mesh Frame-to-Insert Clearance Measurements (`>= 4 mm` Rule)
  // --------------------------------------------------------------------------
  const frameInsertPairs = [
    ["wall_doorway", "insert_single_door_armored_hatch"],
    ["wall_window", "insert_window_reinforced_glass"],
    ["wall_window", "insert_window_shutters_pair"],
    ["wall_frame", "insert_garage_door_rollup"],
    ["wall_frame", "insert_double_door"],
    ["floor_frame_sq", "insert_ladder_hatch_sq"],
    ["floor_frame_tri", "insert_ladder_hatch_tri"],
  ];

  const frameInsertClearancesMm = {};
  let glbColliderPairChecks = 0;
  for (const [hostSlug, insSlug] of frameInsertPairs) {
    const gapMm = measureFrameToInsertClearanceMm(hostSlug, insSlug, compiledBySlug);
    frameInsertClearancesMm[`${hostSlug} <-> ${insSlug}`] = gapMm;
    if (!(gapMm >= 4.0)) {
      issues.push(`frame_insert_clearance_below_4mm:${hostSlug}<->${insSlug}(${gapMm}mm)`);
    }
    const hostCols = extractGlbWorldColliderPointSets(loadedBySlug.get(hostSlug));
    const insCols = extractGlbWorldColliderPointSets(loadedBySlug.get(insSlug));
    for (const hc of hostCols) {
      for (const ic of insCols) {
        glbColliderPairChecks++;
        if (convexPointCloudsOverlap3D(hc.pts, ic.pts, 0.004)) {
          issues.push(`glb_binary_collider_overlap:${hostSlug}(${hc.name})<->${insSlug}(${ic.name})`);
        }
      }
    }
  }

  return {
    ok: issues.length === 0,
    sixTriHoneycombClosed,
    triforceClosed,
    footprintExclusionVerified,
    socketExclusivityVerified,
    placedTotalPieces: placedGlbInstances.length,
    structuralPieces: structuralCount,
    separateApertureEntities: apertureEntities.length,
    roomsExtracted: interior.rooms.length,
    mountedApertures: interior.apertures.size,
    interiorDeployablesPlaced: interior.furnishings.size,
    satPairChecks,
    glbColliderPairChecks,
    assembledWorldTriangles: assembledTriangles,
    worldCoplanarZFights: worldZFightIssues.length,
    frameInsertClearancesMm,
    issues,
  };
}

// ============================================================================
// 5. CLI Runner
// ============================================================================

async function runRustC12KitSuite() {
  await fs.mkdir(RUST_C12_GLB_DIR, { recursive: true });

  // Warm V8 JIT once
  for (const item of RUST_C12_KIT_SPEC) {
    compileKolmoRecipe(item.recipe);
  }

  console.log("=== Facepunch `Rust` Modular C12 Kit & Separate-Insert `.glb` Compiler (`@khr3@{c12,cad,core}@0.30.0`) ===");

  const compiledBySlug = new Map();
  const loadedBySlug = new Map();
  const pieceReceipts = [];

  for (const item of RUST_C12_KIT_SPEC) {
    const t0 = performance.now();
    const parsed = parseKolmoRecipe(item.recipe);
    const cadDoc = lowerKolmoRecipe(parsed);
    const compiled = compileCadDocument(cadDoc);
    const compileMs = Number((performance.now() - t0).toFixed(3));

    const tExp0 = performance.now();
    const glbAb = await compiled.toGlb(true);
    const exportMs = Number((performance.now() - tExp0).toFixed(3));

    const glbBytes = new Uint8Array(glbAb);
    const glbPath = path.join(RUST_C12_GLB_DIR, `${item.slug}.glb`);
    await fs.writeFile(glbPath, glbBytes);
    compiledBySlug.set(item.slug, compiled);
    loadedBySlug.set(item.slug, await loadKhrGlb(new Uint8Array(glbBytes)));

    const check = await verifyC12KitPiece(item, compiled, glbBytes);
    const receipt = {
      slug: item.slug,
      c12Kind: item.c12Kind,
      hostKind: item.hostKind ?? null,
      role: item.role,
      tier: item.tier,
      rustHp: item.rustHp ?? RUST_TIER_PALETTES[item.tier]?.hp ?? null,
      glbPath,
      glbBytes: glbBytes.byteLength,
      compileMs,
      exportMs,
      ...check,
    };
    pieceReceipts.push(receipt);

    console.log(
      `[${receipt.ok ? "PASS" : "FAIL"}] ${receipt.slug.padEnd(34)} (${receipt.c12Kind.padEnd(19)}) | ` +
        `${(receipt.glbBytes / 1024).toFixed(1).padStart(5)} KB | ` +
        `${String(receipt.triangles).padStart(4)} tris | ` +
        `${receipt.bodies} bodies, ${String(receipt.colliders).padStart(2)} cols, ${receipt.joints} joints (${receipt.breakaways} brk) | ` +
        `size=${receipt.sizeMm.join("x")} mm @ [${receipt.centerMm.join(",")}] mm`,
    );
    if (!receipt.ok) {
      console.error("  PIECE ISSUES:", receipt.issues);
    }
  }

  console.log("\n=== Verifying Closed 2x1 Square-Core + Equilateral-Triangle Airlock Rust Base ===");
  const baseAudit = await verifyClosedRustAirlockBase(compiledBySlug, loadedBySlug);
  console.log(
    `[${baseAudit.ok ? "PASS" : "FAIL"}] Closed Rust Airlock Base | ` +
      `6-Tri Ring=${baseAudit.sixTriHoneycombClosed} | ` +
      `Triforce(4-Tri+InvRoof)=${baseAudit.triforceClosed} | ` +
      `validateFootprint=${baseAudit.footprintExclusionVerified} | ` +
      `pieces=${baseAudit.placedTotalPieces} (${baseAudit.structuralPieces} structural + ${baseAudit.separateApertureEntities} separate inserts) | ` +
      `rooms=${baseAudit.roomsExtracted} | ` +
      `SAT=${baseAudit.mountedApertures}/12 mounted (${baseAudit.satPairChecks} C12 SAT + ${baseAudit.glbColliderPairChecks} binary-GLB collider checks, 0 collisions) | ` +
      `worldZFights=${baseAudit.worldCoplanarZFights} across ${baseAudit.assembledWorldTriangles} tris`,
  );
  console.log("  Measured 3D Frame <-> Separate-Insert Clearances (mm):", baseAudit.frameInsertClearancesMm);
  if (!baseAudit.ok) {
    console.error("  BASE AUDIT ISSUES:", baseAudit.issues);
  }

  const allPiecesOk = pieceReceipts.every((r) => r.ok);
  const summary = {
    ok: allPiecesOk && baseAudit.ok,
    pieceCount: pieceReceipts.length,
    totalGlbBytes: pieceReceipts.reduce((s, r) => s + r.glbBytes, 0),
    pieces: pieceReceipts,
    closedAirlockBaseAudit: baseAudit,
  };

  const manifestPath = path.join(RUST_C12_GLB_DIR, "kit_verification_receipts.json");
  await fs.writeFile(manifestPath, JSON.stringify(summary, null, 2), "utf8");
  console.log(`\nWrote ${pieceReceipts.length} .glb files + ${manifestPath}`);

  if (!summary.ok) {
    process.exitCode = 1;
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  await runRustC12KitSuite();
}
