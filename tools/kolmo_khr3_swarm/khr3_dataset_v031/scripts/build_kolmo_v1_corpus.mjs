#!/usr/bin/env node
/**
 * @fileoverview Builds and 100%-verifies the unified `3,500+`-row `kolmo/v1` (`KhrCadDocument` JSON + YAML)
 * multi-domain training & RLVR corpus in `D:\khr3-dataset\data_kolmo_v1\`.
 *
 * Combines & deduplicates:
 *   1. All `2,728` lowered non-CSG CubicWave Python `sand3d` assets (`sand3d_to_khr3.py`, quarantining CSG loudly).
 *   2. All `27` salvaged closed 2-manifold `garage/*.py` (`12/12` w/ recessed wheel arches, `perforated` windows,
 *      4 revolute axles, `ecctrl` sockets) and `armory/*.py` (`15/15` w/ `Firearm` sockets).
 *   3. All `14` Facepunch-Rust C12 structural + separate operable socket-insertable templates × 5 material tiers = `70` C12 variants.
 *   4. All `6` polyglot domain archetypes + `960` integer-`mm` parametric variations across cars, launchers,
 *      boats, aircraft/helis, roadside junk, and trees/foliage = `966` polyglot rows.
 *
 * Runs every single candidate through `@khr3/cad@0.31.0` `compileCadDocument()` + `analyzeGeometry()` +
 * `compiled.toGlb(true)` + `@khr3/core@0.31.0` `validateKhrGlb()`, keeping ONLY rows with `ok === true`,
 * `0` `trimesh` colliders, finite coordinates, positive signed volume, closed 2-manifold solids, and valid KHR physics.
 *
 * Emits stratified `data_kolmo_v1/train.jsonl`, `data_kolmo_v1/valid.jsonl` (strict 0 leakage across `baseAssetId`),
 * and `data_kolmo_v1/manifest.json`.
 */
import { spawnSync } from 'node:child_process';
import crypto from 'node:crypto';
import fs from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

import {
  lowerKolmoRecipe,
  parseKolmoRecipe,
  serializeKolmoYaml,
} from '../src/kolmo_v1.mjs';
import { verifyCadDocument } from '../src/verify.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT_DIR = path.resolve(__dirname, '..');
const OUT_DIR = path.join(ROOT_DIR, 'data_kolmo_v1');
const CACHE_DIR = path.join(OUT_DIR, '.cache');

const PY_EXE = existsSync('D:/CubicWave/.venv-train-cu128/Scripts/python.exe')
  ? 'D:/CubicWave/.venv-train-cu128/Scripts/python.exe'
  : 'python';

const SALVAGED_ROOT = 'D:/AI/kolmo_swarm/salvaged_vehicles_and_armory';
const MASHUP_ROOT = 'D:/CubicWave/out_sand3d_mashup';
const SWARM_TOOLS = 'D:/CubicWave/tools/kolmo_khr3_swarm';

const SYSTEM_PROMPT_KOLMO_YAML =
  'You author deterministic, watertight, physics-ready 3D CAD assets in `kolmo/v1` YAML (`kolmo: 1`, `units: mm`) targeting `@khr3/cad@0.31.0` and `@khr3/core@0.31.0` (`KHR_physics_rigid_bodies` + `KHR_implicit_shapes`). Keep coordinates in Y-up integer millimeters (`mm`), unit `[1, 1, 1]` node scales, closed 2-manifold solids, zero `trimesh` colliders (use `box`, `cyl`, `cap`, `sphere`, `tub`, `annulus`, `arch`, `poly`, `sidePoly`, `revolve`, `sweep`), and attach required domain sockets and articulated joints.';

const SYSTEM_PROMPT_KOLMO_JSON =
  'You author deterministic, watertight, physics-ready 3D CAD assets in `kolmo/v1` JSON (`{"kolmo":1,"units":"mm",...}`) targeting `@khr3/cad@0.31.0` and `@khr3/core@0.31.0` (`KHR_physics_rigid_bodies` + `KHR_implicit_shapes`). Keep coordinates in Y-up integer millimeters (`mm`), unit `[1, 1, 1]` node scales, closed 2-manifold solids, zero `trimesh` colliders, and attach required domain sockets and articulated joints.';

const SYSTEM_PROMPT_KHR_CAD_JSON =
  'You author deterministic, watertight, physics-ready `@khr3/cad@0.31.0` `KhrCadDocument` JSON (SI meters, Y-up) compiling directly via `compileCadDocument()` to Khronos `KHR_physics_rigid_bodies` + `KHR_implicit_shapes` `.glb` binaries. Maintain `[1, 1, 1]` unit node scales, closed 2-manifold solids (`box`, `cylinder`, `sphere`, `capsule`, `hollowBox`, `profile`, `revolve`, `sweep`, `panel`), zero `trimesh` colliders, and exact articulated joints and sockets.';

function hashFloat01(key) {
  const h = crypto.createHash('sha1').update(key).digest();
  return h.readUInt32BE(0) / 0xffffffff;
}

function roundNums(val, decimals = 5) {
  if (typeof val === 'number') {
    if (Number.isInteger(val)) return val;
    return Number(val.toFixed(decimals));
  }
  if (Array.isArray(val)) return val.map((x) => roundNums(x, decimals));
  if (val && typeof val === 'object') {
    const out = {};
    for (const [k, v] of Object.entries(val)) {
      if (v !== undefined) out[k] = roundNums(v, decimals);
    }
    return out;
  }
  return val;
}

function collectSocketIds(docOrRecipe) {
  const ids = new Set();
  const addFrom = (s) => {
    if (!s) return;
    if (Array.isArray(s)) {
      for (const it of s) if (it?.id) ids.add(String(it.id));
    } else if (typeof s === 'object') {
      for (const k of Object.keys(s)) ids.add(String(k));
    }
  };
  addFrom(docOrRecipe.sockets);
  const bodies = Array.isArray(docOrRecipe.bodies)
    ? docOrRecipe.bodies
    : Object.values(docOrRecipe.bodies ?? {});
  for (const b of bodies) addFrom(b?.sockets);
  return [...ids];
}

async function extractPyDocstring(pyPath, fallbackStem) {
  try {
    const src = await fs.readFile(pyPath, 'utf8');
    const m = src.match(/^\s*(?:"""([\s\S]*?)"""|'''([\s\S]*?)''')/);
    if (m) {
      const raw = (m[1] || m[2] || '').trim().split(/\n\s*\n/)[0].replace(/\s+/g, ' ').trim();
      if (raw) return raw.slice(0, 280);
    }
  } catch {
    // fallback below
  }
  return fallbackStem.replace(/_/g, ' ').trim();
}

// ============================================================================
// 1. Ensure All 3,057 CubicWave `sand3d` Programs Are Lowered & Cached
// ============================================================================

async function ensureSand3dBatchCache(forceRefresh = false) {
  await fs.mkdir(CACHE_DIR, { recursive: true });
  const jsonlPath = path.join(CACHE_DIR, 'cubicwave_sand3d_lowered.jsonl');
  const reportPath = path.join(CACHE_DIR, 'cubicwave_sand3d_report.json');

  if (forceRefresh || !existsSync(jsonlPath) || !existsSync(reportPath)) {
    console.log('[1/5] Running batch_convert_sand3d.py across all 3,057 CubicWave sand3d programs...');
    const pyScript = path.join(__dirname, 'batch_convert_sand3d.py');
    const res = spawnSync(PY_EXE, [pyScript, '--out-dir', CACHE_DIR], {
      cwd: ROOT_DIR,
      stdio: 'inherit',
      encoding: 'utf8',
    });
    if (res.status !== 0) {
      throw new Error(`batch_convert_sand3d.py exited with status ${res.status}`);
    }
  }

  const report = JSON.parse(await fs.readFile(reportPath, 'utf8'));
  const rawLines = (await fs.readFile(jsonlPath, 'utf8')).split('\n').filter(Boolean);
  const items = rawLines.map((l) => JSON.parse(l));
  return { report, items };
}

// ============================================================================
// 2. Load 27 Salvaged Closed 2-Manifold Garage Vehicles (12) & Armory Launchers (15)
// ============================================================================

async function loadSalvagedVehiclesAndArmory() {
  const items = [];
  for (const dom of ['garage', 'armory']) {
    const dir = path.join(SALVAGED_ROOT, dom);
    if (!existsSync(dir)) {
      throw new Error(`Missing salvaged directory ${dir}`);
    }
    const files = (await fs.readdir(dir)).filter((f) => f.endsWith('.cad.json')).sort();
    for (const f of files) {
      const id = f.slice(0, -'.cad.json'.length);
      const doc = roundNums(JSON.parse(await fs.readFile(path.join(dir, f), 'utf8')), 5);
      const pyPath = path.join(MASHUP_ROOT, dom, `${id}.py`);
      const pyBrief = await extractPyDocstring(pyPath, id);
      const richBrief =
        dom === 'garage'
          ? `${pyBrief} Salvaged closed 2-manifold vehicle with recessed open wheel-arch cavities, perforated window frames, 4 live revolute axle-jointed wheel bodies, and Kolmo ecctrl vehicle sockets.`
          : `${pyBrief} Salvaged closed 2-manifold launcher with open-bore annulus barrel, articulated action joint, and Kolmo Firearm sockets (Socket_Hand_R, Socket_Muzzle, Socket_Eject).`;
      items.push({
        id,
        baseAssetId: id,
        source: `salvaged_${dom}`,
        domain: dom === 'garage' ? 'car' : 'launcher',
        category: dom === 'garage' ? 'salvaged_vehicles' : 'salvaged_armory',
        brief: richBrief,
        completionFormat: 'khr-cad-json',
        doc,
      });
    }
  }
  return items;
}

// ============================================================================
// 3. Build 14 Facepunch-Rust C12 Templates × 5 Material Tiers = 70 C12 Variants
// ============================================================================

async function buildRustC12Variants() {
  const rustModUrl = pathToFileURL(path.join(SWARM_TOOLS, 'rust_c12_kit_proto.mjs')).href;
  const { RUST_C12_KIT_SPEC, RUST_TIER_PALETTES } = await import(rustModUrl);
  const tiers = ['twig', 'wood', 'stone', 'sheet_metal', 'armored'];
  const items = [];

  for (const spec of RUST_C12_KIT_SPEC) {
    const baseAssetId = `rust_c12_${spec.slug}`;
    for (const tier of tiers) {
      const pal = RUST_TIER_PALETTES[tier];
      const baseClone = JSON.parse(JSON.stringify(spec.recipe));
      const tierPascal = tier
        .split('_')
        .map((w) => w[0].toUpperCase() + w.slice(1))
        .join('');
      baseClone.name = `${spec.recipe.name}_${tierPascal}`;
      baseClone.mats = {
        ...baseClone.mats,
        core: pal.core,
        face: pal.face,
        trim: pal.trim,
        accent: pal.accent,
        hqmArmor: pal.core,
        hqmPlate: pal.face,
        galvSheet: pal.face,
        timberOak: pal.face,
        darkSteel: pal.trim,
        timberDark: pal.trim,
        rustPrimer: pal.accent,
      };
      baseClone.extras = {
        ...(baseClone.extras ?? {}),
        domain: 'c12',
        c12Kind: spec.c12Kind,
        role: spec.role,
        ...(spec.hostKind ? { hostKind: spec.hostKind } : {}),
        tier,
        rustHp: pal.hp,
      };

      const isCanonicalTier = tier === spec.tier;
      const id = isCanonicalTier ? baseAssetId : `${baseAssetId}__tier_${tier}`;
      const roleDesc =
        spec.role === 'aperture'
          ? `Separate operable socket-insertable C12 aperture item (${spec.c12Kind} mounting into ${spec.hostKind})`
          : `Modular C12 cyclotomic Z[1/2, sqrt(3)] structural building piece (${spec.c12Kind})`;
      const brief = `${roleDesc} in ${tier.replace('_', ' ')} tier (${pal.hp} HP), exact C12 envelope ${spec.expectedSizeMm.join('x')} mm centered at [${spec.expectedCenterMm.join(', ')}] mm.`;

      items.push({
        id,
        baseAssetId,
        source: 'rust_c12_kit',
        domain: 'c12',
        category: spec.role === 'aperture' ? 'c12_operable_inserts' : 'c12_structural',
        brief,
        completionFormat: 'kolmo-v1-yaml',
        kolmoRecipe: roundNums(baseClone, 4),
        expectedMinYMm: spec.expectedCenterMm[1] - spec.expectedSizeMm[1] * 0.5,
      });
    }
  }
  return items;
}

// ============================================================================
// 4. Build 6 Canonical Polyglot Archetypes + 960 Parametric Integer-mm Variants
// ============================================================================

function makeParametricCar(subIdx, varIdx) {
  const subFamilies = [
    { key: 'fastback_coupe', label: 'fastback sport coupe', cabTopRatio: 0.52, spoiler: true, bed: false },
    { key: 'rally_hatchback', label: '3-door rally hatchback', cabTopRatio: 0.72, spoiler: true, bed: false },
    { key: 'executive_sedan', label: '4-door executive touring sedan', cabTopRatio: 0.62, spoiler: false, bed: false },
    { key: 'utility_pickup', label: 'single-cab utility pickup truck', cabTopRatio: 0.36, spoiler: false, bed: true },
    { key: 'armored_wagon', label: 'estate station wagon', cabTopRatio: 0.82, spoiler: false, bed: false },
  ];
  const fam = subFamilies[subIdx];
  const paints = ['#e59a18', '#c82829', '#1f5aa6', '#2c7a4b', '#d9dde2', '#5b3e96', '#d85c27', '#263238'];
  const paint = paints[varIdx % paints.length];

  const wheelR = 290 + (varIdx % 5) * 15; // 290..350 mm
  const trackHalf = 720 + ((varIdx >> 1) % 5) * 25; // 720..820 mm
  const wheelbaseHalf = 1220 + ((varIdx * 3) % 6) * 45; // 1220..1445 mm
  const bodyW = trackHalf * 2 + 120;
  const bodyLen = wheelbaseHalf * 2 + 1160;
  const beltH = 380 + (varIdx % 4) * 20;
  const floorY0 = Math.max(170, wheelR - 90);
  const deckY = floorY0 + 120 + beltH;
  const roofY = deckY + 440 + (varIdx % 3) * 25;
  const clipLen = Math.round((bodyLen - 1240) * 0.5);
  const clipZ = Math.round(620 + clipLen * 0.5);

  const solids = [
    { name: 'FloorPan', box: [bodyW - 220, 120, bodyLen - 260], y0: floorY0, mat: 'trim' },
    { name: 'FrontClip', box: [bodyW, beltH, clipLen], y0: floorY0 + 120, at: [0, 0, clipZ], mat: 'paint' },
    fam.bed
      ? { name: 'CargoBedTub', tub: [bodyW, beltH, clipLen, 65], y0: floorY0 + 120, at: [0, 0, -clipZ], open: '+y', mat: 'paint' }
      : { name: 'RearClip', box: [bodyW + 16, beltH + 16, clipLen], y0: floorY0 + 120, at: [0, 0, -clipZ], mat: 'paint' },
    { name: 'CenterTub', box: [bodyW - 210, beltH, 1240], y0: floorY0 + 120, mat: 'trim' },
    {
      name: 'CabinGreenhouse',
      width: bodyW - 240,
      mat: 'paint',
      sidePoly: fam.bed
        ? [[-180, deckY], [720, deckY], [440, roofY], [-160, roofY]]
        : [[-Math.round(bodyLen * 0.31), deckY], [680, deckY], [260, roofY], [-Math.round(bodyLen * 0.31 * fam.cabTopRatio), roofY]],
    },
    {
      name: 'CabinGlazing',
      width: bodyW - 224,
      mat: 'glass',
      sidePoly: fam.bed
        ? [[-140, deckY + 28], [650, deckY + 28], [410, roofY - 32], [-130, roofY - 32]]
        : [[-Math.round(bodyLen * 0.27), deckY + 28], [600, deckY + 28], [230, roofY - 32], [-Math.round(bodyLen * 0.27 * fam.cabTopRatio), roofY - 32]],
    },
    { name: 'FrontBumper', box: [bodyW - 32, 136, 120], at: [0, floorY0 + 160, 620 + clipLen + 52], mat: 'trim' },
    { name: 'RearBumper', box: [bodyW - 24, 144, 120], at: [0, floorY0 + 168, -(620 + clipLen + 52)], mat: 'trim' },
    { name: 'Headlamp', box: [220, 80, 32], at: [Math.round(bodyW * 0.33), floorY0 + 120 + Math.round(beltH * 0.62), 620 + clipLen + 8], mat: 'headlamp', mirror: 'x' },
    { name: 'Taillamp', box: [260, 84, 32], at: [Math.round(bodyW * 0.33), floorY0 + 120 + Math.round(beltH * 0.66), -(620 + clipLen + 8)], mat: 'taillamp', mirror: 'x' },
    { name: 'AxleFront', cyl: [40, trackHalf * 2], at: [0, wheelR, wheelbaseHalf], rz: 90, mat: 'steel' },
    { name: 'AxleRear', cyl: [40, trackHalf * 2], at: [0, wheelR, -wheelbaseHalf], rz: 90, mat: 'steel' },
    { name: 'TireF', cyl: [wheelR, 210], at: [trackHalf, wheelR, wheelbaseHalf], rz: 90, mat: 'rubber', mirror: 'x' },
    { name: 'TireR', cyl: [wheelR, 220], at: [trackHalf, wheelR, -wheelbaseHalf], rz: 90, mat: 'rubber', mirror: 'x' },
    { name: 'RimF', annulus: [Math.round(wheelR * 1.32), 130, 222, 12], at: [trackHalf, wheelR, wheelbaseHalf], rz: 90, mat: 'chrome', mirror: 'x' },
    { name: 'RimR', annulus: [Math.round(wheelR * 1.32), 130, 232, 12], at: [trackHalf, wheelR, -wheelbaseHalf], rz: 90, mat: 'chrome', mirror: 'x' },
  ];
  if (fam.spoiler) {
    solids.push({
      name: 'RearSpoiler',
      box: [bodyW - 140, 56, 140],
      at: [0, deckY + 42, -Math.round(bodyLen * 0.5 - 120)],
      rx: -14,
      mat: 'paint',
    });
  }

  const hoodLen = Math.max(680, clipLen - 120);
  const doorY = floorY0 + 120 + Math.round(beltH * 0.5);
  const doorX = Math.round(bodyW * 0.5 - 52);

  const recipe = {
    kolmo: 1,
    name: `PolyglotCar_${fam.key}_v${varIdx + 1}`,
    units: 'mm',
    mats: {
      paint: [paint, 0.3, 0.28],
      trim: ['#1c2026', 0.8, 0.08],
      glass: ['#22364a', 0.14, 0.12],
      headlamp: ['#f2f7ff', 0.12, 0.05],
      taillamp: ['#d92020', 0.2, 0.05],
    },
    extras: { domain: 'garage', archetype: fam.key },
    bodies: [
      {
        id: 'Chassis',
        motion: 'fixed',
        friction: 0.72,
        sockets: {
          Socket_DriverSeat: [Math.round(trackHalf * 0.46), floorY0 + 260, -60],
          Socket_DriverExit: [trackHalf + 340, floorY0 + 80, -60],
          wheel_fl: { at: [trackHalf, wheelR, wheelbaseHalf], extras: { ecctrl: { steer: true, drive: false, radius: +(wheelR * 0.001).toFixed(3) } } },
          wheel_fr: { at: [-trackHalf, wheelR, wheelbaseHalf], extras: { ecctrl: { steer: true, drive: false, radius: +(wheelR * 0.001).toFixed(3) } } },
          wheel_rl: { at: [trackHalf, wheelR, -wheelbaseHalf], extras: { ecctrl: { steer: false, drive: true, radius: +(wheelR * 0.001).toFixed(3) } } },
          wheel_rr: { at: [-trackHalf, wheelR, -wheelbaseHalf], extras: { ecctrl: { steer: false, drive: true, radius: +(wheelR * 0.001).toFixed(3) } } },
        },
        solids,
      },
      {
        id: 'Hood',
        mass: 16,
        solids: [{ name: 'HoodPanel', box: [bodyW - 180, 32, hoodLen], at: [0, deckY + 20, clipZ], mat: 'paint' }],
        joint: {
          parent: 'Chassis',
          kind: 'revolute',
          seam: ['Hood', 'HoodPanel', ['-z', '-y'], '+y'],
          rangeDeg: [0, 62],
          latchNm: 16,
          damping: 2.4,
        },
      },
      {
        id: 'DoorL',
        mass: 22,
        solids: [{ name: 'DoorSlabL', box: [116, beltH - 16, 1244], at: [doorX, doorY, 0], mat: 'paint' }],
        joint: {
          parent: 'Chassis',
          kind: 'revolute',
          seam: ['DoorL', 'DoorSlabL', ['+z', '-x'], '+x'],
          rangeDeg: [0, 68],
          latchNm: 14,
          damping: 2.0,
        },
      },
      {
        id: 'DoorR',
        mass: 22,
        solids: [{ name: 'DoorSlabR', box: [116, beltH - 16, 1244], at: [-doorX, doorY, 0], mat: 'paint' }],
        joint: {
          parent: 'Chassis',
          kind: 'revolute',
          seam: ['DoorR', 'DoorSlabR', ['+z', '+x'], '-x'],
          rangeDeg: [0, 68],
          latchNm: 14,
          damping: 2.0,
        },
      },
    ],
  };

  return {
    baseAssetId: `polyglot_car_${fam.key}`,
    id: `polyglot_car_${fam.key}_v${String(varIdx + 1).padStart(2, '0')}`,
    domain: 'car',
    category: 'polyglot_vehicles',
    brief: `Integer-mm ${fam.label} (${bodyW}x${roofY}x${bodyLen} mm class, ${wheelR} mm wheel radius) with hinged hood and twin side doors on revolute joints plus Kolmo ecctrl wheel & driver sockets.`,
    recipe,
  };
}

function makeParametricLauncher(subIdx, varIdx) {
  const subFamilies = [
    { key: 'plasma_launcher', label: 'heavy recoil plasma grenade launcher', hasShield: true, bore: 48 },
    { key: 'gauss_carbine', label: 'compact electromagnetic gauss carbine', hasShield: false, bore: 26 },
    { key: 'breach_shotgun', label: 'tactical open-bore breaching launcher', hasShield: false, bore: 36 },
    { key: 'siege_mortar_gun', label: 'shoulder-fired siege mortar cannon', hasShield: true, bore: 58 },
    { key: 'flare_blaster', label: 'industrial rescue flare & line launcher', hasShield: false, bore: 40 },
  ];
  const fam = subFamilies[subIdx];
  const accents = ['#f26419', '#d9a420', '#2e86de', '#27ae60', '#c0392b', '#8e44ad'];
  const accent = accents[varIdx % accents.length];

  const frameLen = 300 + (varIdx % 6) * 35; // 300..475 mm
  const barrelLen = 210 + ((varIdx >> 1) % 6) * 40; // 210..410 mm
  const recW = 72 + (varIdx % 4) * 8;
  const gripH = 124 + (varIdx % 3) * 12;
  const boreY = gripH + 88;
  const shroudR1 = Math.round(fam.bore * 0.85) + 12;
  const shroudR2 = Math.round(fam.bore * 0.68) + 10;
  const muzzleZ = Math.round(frameLen * 0.5 + barrelLen + 10);
  const slideTravel = 52 + (varIdx % 4) * 10;
  const bipodLen = boreY - 68;

  const bodies = [
    {
      id: 'Receiver',
      motion: 'fixed',
      sockets: {
        Socket_Muzzle: [0, boreY, muzzleZ + 26],
        Socket_Hand_R: [0, Math.round(gripH * 0.65), -96],
        Socket_Eject: [Math.round(recW * 0.5 + 8), boreY, 24],
      },
      solids: [
        { name: 'GripBasePad', box: [54, 18, 84], y0: 0, at: [0, 0, -108], mat: 'dark' },
        { name: 'PistolGrip', box: [42, gripH, 60], at: [0, 18 + Math.round(gripH * 0.48), -96], rx: 14, mat: 'accent' },
        { name: 'BipodStandLeg', cyl: [15, 10, bipodLen], at: [Math.round(recW * 0.56), Math.round(bipodLen * 0.52) + 14, Math.round(frameLen * 0.32)], rz: 18, mat: 'steel', mirror: 'x' },
        { name: 'LowerFrame', box: [recW, 84, frameLen], at: [0, boreY - 46, 30], mat: 'gunmetal' },
        { name: 'TriggerGuard', annulus: [60, 36, 16, 8], at: [0, gripH - 6, -46], rz: 90, mat: 'gunmetal' },
        { name: 'TaperedShroud', cyl: [shroudR1, shroudR2, barrelLen], at: [0, boreY, Math.round(frameLen * 0.5 + barrelLen * 0.5 - 10)], rx: 90, mat: 'accent' },
        { name: 'MuzzleBrakeBore', annulus: [fam.bore + 36, fam.bore, 48, 12], at: [0, boreY, muzzleZ], rx: 90, mat: 'brass' },
        { name: 'EnergyCell', cap: [26, 20, 110], at: [0, boreY - 82, 110], rx: 90, mat: 'cell' },
      ],
    },
    {
      id: 'RecoilSlide',
      mass: 1.5,
      solids: [
        { name: 'BoltCarrier', box: [recW - 10, 48, Math.round(frameLen * 0.64)], at: [0, boreY + 18, 12], mat: 'steel' },
        { name: 'TopOpticRail', box: [30, 16, Math.round(frameLen * 0.56)], at: [0, boreY + 50, 16], mat: 'gunmetal' },
      ],
      joint: {
        parent: 'Receiver',
        kind: 'prismatic',
        pivot: [0, boreY + 18, 12],
        axis: [0, 0, -1],
        rangeMm: [0, slideTravel],
        drive: { mode: 'force', posMm: 0, k: 440, c: 20, maxF: 170 },
      },
    },
  ];

  if (fam.hasShield) {
    bodies.push({
      id: 'BlastShield',
      mass: 0.8,
      solids: [
        { name: 'ShieldWing', box: [80, 124, 14], at: [recW, boreY + 10, Math.round(frameLen * 0.45)], ry: -12, mat: 'accent', mirror: 'x' },
        { name: 'ShieldBridge', box: [recW * 2 + 16, 28, 26], at: [0, boreY + 58, Math.round(frameLen * 0.44)], mat: 'gunmetal' },
      ],
      joint: {
        parent: 'Receiver',
        kind: 'revolute',
        seam: ['BlastShield', 'ShieldBridge', ['-z', '-y'], '+y'],
        rangeDeg: [0, 72],
        latchNm: 4.0,
        damping: 0.6,
      },
    });
  }

  const recipe = {
    kolmo: 1,
    name: `PolyglotLauncher_${fam.key}_v${varIdx + 1}`,
    units: 'mm',
    mats: {
      accent: [accent, 0.36, 0.2],
      gunmetal: ['#2b313a', 0.44, 0.82],
      cell: ['#38d6ff', 0.16, 0.15],
    },
    extras: { domain: 'equipment', archetype: fam.key },
    bodies,
  };

  return {
    baseAssetId: `polyglot_launcher_${fam.key}`,
    id: `polyglot_launcher_${fam.key}_v${String(varIdx + 1).padStart(2, '0')}`,
    domain: 'launcher',
    category: 'polyglot_launchers',
    brief: `Articulated ${fam.label} with ${fam.bore} mm open-bore annulus muzzle brake, ${slideTravel} mm prismatic recoil bolt carrier${fam.hasShield ? ', hinged blast shield,' : ''} and Kolmo Firearm sockets (Socket_Hand_R, Socket_Muzzle, Socket_Eject).`,
    recipe,
  };
}

function makeParametricBoat(subIdx, varIdx) {
  const subFamilies = [
    { key: 'cabin_cruiser', label: 'marina cabin cruiser motorboat', hasCabin: true },
    { key: 'harbor_patrol_skiff', label: 'open-console harbor patrol skiff', hasCabin: false },
    { key: 'coastal_trawler', label: 'pilothouse coastal work boat', hasCabin: true },
    { key: 'bay_runabout', label: 'sport bowrider bay runabout', hasCabin: false },
    { key: 'utility_launch', label: 'marina tender utility launch', hasCabin: true },
  ];
  const fam = subFamilies[subIdx];
  const hullColors = ['#1c3d6e', '#8c2626', '#1e5e4a', '#2b3440', '#c97a1e', '#2f5d8c'];
  const hullHex = hullColors[varIdx % hullColors.length];

  const beamW = 1660 + (varIdx % 5) * 110; // 1660..2100 mm
  const hullHalfL = 1950 + ((varIdx >> 1) % 6) * 160; // 1950..2750 mm
  const freeboardY = 760 + (varIdx % 4) * 55; // 760..925 mm
  const keelH = 130;
  const tubLen = Math.round(hullHalfL * 0.84);
  const foreLen = hullHalfL - 220;

  const solids = [
    { name: 'KeelSkeg', box: [210, keelH, Math.round(hullHalfL * 1.55)], y0: 0, at: [0, 0, -100], mat: 'hull' },
    {
      name: 'ChineHull',
      width: beamW,
      mat: 'hull',
      sidePoly: [
        [-hullHalfL, keelH],
        [Math.round(hullHalfL * 0.68), keelH],
        [hullHalfL + 120, freeboardY],
        [-hullHalfL, freeboardY],
      ],
    },
    {
      name: 'AftCockpitTub',
      tub: [beamW - 100, 480, tubLen, 85],
      y0: freeboardY - 130,
      at: [0, 0, -Math.round(hullHalfL - tubLen * 0.5 - 72)],
      open: '+y',
      mat: 'teak',
    },
    {
      name: 'Foredeck',
      box: [beamW - 40, 150, foreLen],
      y0: freeboardY,
      at: [0, 0, Math.round(hullHalfL - foreLen * 0.5)],
      mat: 'gelcoat',
    },
    { name: 'BowFender', cap: [80, 56, 240], at: [0, freeboardY + 90, hullHalfL + 130], mat: 'fender' },
    { name: 'SideFender', cyl: [88, 72, 340], at: [Math.round(beamW * 0.5 + 52), freeboardY - 160, -360], mat: 'fender', mirror: 'x' },
    { name: 'TransomMount', box: [400, 260, 150], at: [0, freeboardY - 180, -hullHalfL], mat: 'steel' },
  ];

  if (fam.hasCabin) {
    const cabH = 620 + (varIdx % 3) * 50;
    const cabL = Math.round(hullHalfL * 0.54);
    solids.push(
      { name: 'PilothouseCabin', box: [beamW - 420, cabH, cabL], y0: freeboardY + 150, at: [0, 0, 220], mat: 'gelcoat' },
      { name: 'RoofVisor', box: [beamW - 340, 52, cabL + 160], y0: freeboardY + 150 + cabH, at: [0, 0, 190], mat: 'hull' },
      {
        name: 'CabinWindshield',
        width: beamW - 460,
        mat: 'glass',
        sidePoly: [
          [220 + Math.round(cabL * 0.5) - 4, freeboardY + 170],
          [220 + Math.round(cabL * 0.5) + 320, freeboardY + 170],
          [220 + Math.round(cabL * 0.5) - 4, freeboardY + 150 + cabH - 30],
        ],
      },
    );
  } else {
    solids.push(
      { name: 'CenterHelmConsole', box: [640, 540, 520], y0: freeboardY - 40, at: [0, 0, 140], mat: 'gelcoat' },
      { name: 'ConsoleWindscreen', box: [600, 260, 28], y0: freeboardY + 500, at: [0, 0, 360], rx: -18, mat: 'glass' },
    );
  }

  const obZ = -hullHalfL - 210;
  const propY = 200;

  const recipe = {
    kolmo: 1,
    name: `PolyglotBoat_${fam.key}_v${varIdx + 1}`,
    units: 'mm',
    mats: {
      gelcoat: ['#f4f6f9', 0.24, 0.08],
      hull: [hullHex, 0.34, 0.16],
      teak: ['#9b6437', 0.68, 0.04],
      fender: ['#e85d22', 0.5, 0.06],
    },
    extras: { domain: 'marine', archetype: fam.key },
    bodies: [
      {
        id: 'Hull',
        motion: 'fixed',
        friction: 0.55,
        sockets: {
          Socket_Helm: [fam.hasCabin ? 280 : 0, freeboardY + 320, 260],
          Socket_Board: [Math.round(beamW * 0.46), freeboardY + 20, -420],
          thruster_main: { at: [0, propY, obZ - 50], extras: { ecctrl: { maxThrustN: 8500 + varIdx * 150 } } },
        },
        solids,
      },
      {
        id: 'OutboardMotor',
        mass: 36,
        solids: [
          { name: 'MotorCowling', box: [310, 320, 400], at: [0, freeboardY - 20, obZ], mat: 'hull' },
          { name: 'LowerUnitLeg', cyl: [74, 50, freeboardY - 260], at: [0, Math.round((freeboardY + 120) * 0.5) - 60, obZ + 16], mat: 'dark' },
        ],
        joint: {
          parent: 'Hull',
          kind: 'revolute',
          pivot: [0, freeboardY - 180, -hullHalfL - 55],
          axis: [0, 1, 0],
          rangeDeg: [-35, 35],
          drive: { mode: 'force', posDeg: 0, k: 180, c: 18, maxF: 140 },
        },
      },
      {
        id: 'OutboardPropeller',
        mass: 2.4,
        solids: [
          { name: 'PropHub', cyl: [52, 36, 124], at: [0, propY, obZ - 36], rx: 90, mat: 'brass' },
          {
            repeat: { mode: 'radial', count: 3, axis: 'z', r: 68, at: [0, propY, obZ - 58] },
            solid: { name: 'PropBlade', box: [34, 112, 12], ry: 24, mat: 'brass' },
          },
        ],
        joint: {
          parent: 'OutboardMotor',
          kind: 'revolute',
          pivot: [0, propY, obZ - 36],
          axis: [0, 0, 1],
          rangeDeg: null,
          drive: { mode: 'acceleration', vel: 42.0, c: 2.5 },
        },
      },
    ],
  };

  return {
    baseAssetId: `polyglot_boat_${fam.key}`,
    id: `polyglot_boat_${fam.key}_v${String(varIdx + 1).padStart(2, '0')}`,
    domain: 'boat',
    category: 'polyglot_marine',
    brief: `Integer-mm ${fam.label} (${beamW} mm beam, ${hullHalfL * 2} mm hull) with open aft cockpit tub, steerable revolute outboard motor, continuous-drive 3-blade brass propeller, and marine helm/thruster sockets.`,
    recipe,
  };
}

function makeParametricHeli(subIdx, varIdx) {
  const subFamilies = [
    { key: 'scout_heli', label: 'light utility scout helicopter', blades: 4 },
    { key: 'rescue_medevac_heli', label: 'twin-skid search-and-rescue rotorcraft', blades: 4 },
    { key: 'patrol_gyrocopter', label: 'compact two-blade observation helicopter', blades: 2 },
    { key: 'cargo_lifter_heli', label: 'heavy-lift skycrane utility helicopter', blades: 5 },
    { key: 'coastal_guard_heli', label: 'maritime patrol helicopter', blades: 3 },
  ];
  const fam = subFamilies[subIdx];
  const liveries = ['#2f5d8c', '#c93b2b', '#2b6b4c', '#d88c1a', '#3d4854', '#e6edf5'];
  const airframeHex = liveries[varIdx % liveries.length];

  const skidHalfX = 520 + (varIdx % 4) * 40;
  const skidR = 38;
  const cabinW = 1040 + ((varIdx >> 1) % 5) * 70;
  const cabinTopY = 1480 + (varIdx % 4) * 60;
  const boomLen = 2240 + ((varIdx * 3) % 5) * 140;
  const bladeSpan = 1920 + (varIdx % 5) * 130;
  const mastTopY = cabinTopY + 520;
  const boomCenterZ = -780 - Math.round(boomLen * 0.5);
  const tailZ = -780 - boomLen + 90;

  const recipe = {
    kolmo: 1,
    name: `PolyglotHeli_${fam.key}_v${varIdx + 1}`,
    units: 'mm',
    mats: {
      airframe: [airframeHex, 0.34, 0.28],
      hiViz: ['#f5a623', 0.36, 0.16],
    },
    extras: { domain: 'aviation', archetype: fam.key },
    bodies: [
      {
        id: 'Airframe',
        motion: 'fixed',
        sockets: {
          Socket_PilotSeat: [220, 720, 340],
          rotor_mast: [0, mastTopY, 0],
        },
        solids: [
          {
            name: 'LandingSkid',
            mat: 'steel',
            mirror: 'x',
            sweep: {
              sec: ['circle', skidR, 10],
              path: [
                [skidHalfX, skidR, -920],
                [skidHalfX, skidR, 940],
                [skidHalfX, 200, 1220],
              ],
            },
          },
          { name: 'SkidStrutF', cyl: [28, 26, 520], at: [skidHalfX - 130, 240, 520], rz: 32, mat: 'steel', mirror: 'x' },
          { name: 'SkidStrutR', cyl: [28, 26, 520], at: [skidHalfX - 130, 240, -520], rz: 32, mat: 'steel', mirror: 'x' },
          { name: 'BellyKeel', box: [cabinW - 220, 180, 1860], y0: 400, at: [0, 0, 60], mat: 'dark' },
          {
            name: 'FuselageCabin',
            width: cabinW,
            mat: 'airframe',
            sidePoly: [[-880, 580], [1120, 580], [1440, 900], [780, cabinTopY], [-720, cabinTopY]],
          },
          {
            name: 'CanopyGlazing',
            width: cabinW + 16,
            mat: 'glass',
            sidePoly: [[380, 820], [1300, 860], [740, cabinTopY - 60], [380, cabinTopY - 60]],
          },
          { name: 'EngineCowling', box: [cabinW - 320, 300, 1080], y0: cabinTopY, at: [0, 0, -80], mat: 'hiViz' },
          { name: 'RotorMastCollar', cyl: [92, 72, 240], y0: cabinTopY + 300, mat: 'steel' },
          { name: 'TailBoom', cyl: [195, 88, boomLen], at: [0, cabinTopY - 260, boomCenterZ], rx: -90, mat: 'airframe' },
          {
            name: 'VerticalFin',
            width: 64,
            mat: 'hiViz',
            sidePoly: [
              [tailZ - 140, cabinTopY - 320],
              [tailZ + 220, cabinTopY - 320],
              [tailZ - 60, cabinTopY + 360],
              [tailZ - 260, cabinTopY + 320],
            ],
          },
          { name: 'HorizontalStab', box: [880, 34, 220], at: [0, cabinTopY - 250, tailZ + 280], mat: 'hiViz' },
        ],
      },
      {
        id: 'MainRotor',
        mass: 16,
        joint: {
          parent: 'Airframe',
          kind: 'revolute',
          pivot: [0, mastTopY + 20, 0],
          axis: [0, 1, 0],
          rangeDeg: null,
          drive: { mode: 'acceleration', vel: 28.0, c: 4.0 },
        },
        solids: [
          { name: 'MainRotorHub', cyl: [110, 86, 116], y0: mastTopY + 20, mat: 'steel' },
          {
            repeat: { mode: 'radial', count: fam.blades, axis: 'y', r: 0, at: [0, mastTopY + 78, 0] },
            solid: { name: 'MainBlade', box: [bladeSpan, 20, 156], at: [Math.round(bladeSpan * 0.5 + 56), 0, 0], rx: 7, mat: 'dark' },
          },
        ],
      },
      {
        id: 'TailRotor',
        mass: 2.2,
        joint: {
          parent: 'Airframe',
          kind: 'revolute',
          pivot: [72, cabinTopY + 80, tailZ - 80],
          axis: [1, 0, 0],
          rangeDeg: null,
          drive: { mode: 'acceleration', vel: 56.0, c: 2.0 },
        },
        solids: [
          { name: 'TailRotorHub', cyl: [44, 92], at: [74, cabinTopY + 80, tailZ - 80], rz: 90, mat: 'steel' },
          { name: 'TailBlade', box: [16, 640, 82], at: [108, cabinTopY + 80, tailZ - 80], rx: 12, mat: 'hiViz' },
        ],
      },
    ],
  };

  return {
    baseAssetId: `polyglot_heli_${fam.key}`,
    id: `polyglot_heli_${fam.key}_v${String(varIdx + 1).padStart(2, '0')}`,
    domain: 'heli',
    category: 'polyglot_aviation',
    brief: `Grounded tubular-skid ${fam.label} (${fam.blades}-blade main rotor of ${bladeSpan * 2} mm span, tapered cylinder tailboom) with continuous motor-driven MainRotor & TailRotor revolute joints and Socket_PilotSeat.`,
    recipe,
  };
}

function makeParametricJunk(subIdx, varIdx) {
  const subFamilies = [
    { key: 'salvage_dumpster', label: 'industrial roll-off salvage dumpster with hinged flip lid', hasLid: true },
    { key: 'hazmat_hopper', label: 'ribbed scrap-yard steel hopper bin with hinged cover', hasLid: true },
    { key: 'alley_recycling_skip', label: 'corrugated alley recycling skip container with hinged lid', hasLid: true },
    { key: 'foundry_slag_bin', label: 'heavy foundry scrap tub with fork pockets and hinged blast lid', hasLid: true },
    { key: 'dockside_cargo_tote', label: 'weather-beaten dockside salvage bin with hinged top hatch', hasLid: true },
  ];
  const fam = subFamilies[subIdx];
  const binColors = ['#2b533c', '#7a4428', '#2a4b6e', '#5a5e63', '#8c6d23', '#4b3628'];
  const binHex = binColors[varIdx % binColors.length];

  const binW = 1360 + (varIdx % 6) * 90; // 1360..1810 mm
  const binH = 860 + ((varIdx >> 1) % 5) * 70; // 860..1140 mm
  const binD = 980 + ((varIdx * 3) % 5) * 70; // 980..1260 mm
  const skidH = 76;
  const lidY0 = skidH + binH + 6;

  const recipe = {
    kolmo: 1,
    name: `PolyglotJunk_${fam.key}_v${varIdx + 1}`,
    units: 'mm',
    mats: {
      binPaint: [binHex, 0.78, 0.28],
      lidPlastic: ['#1e2228', 0.84, 0.06],
      scrap: ['#8c5535', 0.82, 0.42],
    },
    extras: { domain: 'props', archetype: fam.key },
    bodies: [
      {
        id: 'DumpsterBin',
        motion: 'fixed',
        friction: 0.8,
        solids: [
          { name: 'SkidRunner', box: [116, skidH, binD + 20], y0: 0, at: [Math.round(binW * 0.38), 0, 0], mat: 'rust', mirror: 'x' },
          { name: 'SteelTub', tub: [binW, binH, binD, 52], y0: skidH, open: '+y', mat: 'binPaint' },
          {
            name: 'SideRibs',
            repeat: { mode: 'linear', count: 3, start: [0, 0, -Math.round(binD * 0.3)], step: [0, 0, Math.round(binD * 0.3)] },
            solid: { name: 'WallRib', box: [binW + 48, Math.round(binH * 0.72), 40], y0: skidH + 110, mat: 'binPaint' },
          },
          { name: 'ForkPocket', tub: [124, 124, Math.round(binD * 0.8), 18], y0: skidH + Math.round(binH * 0.38), at: [Math.round(binW * 0.5 + 86), 0, 0], open: '+z', mat: 'rust', mirror: 'x' },
          { name: 'HingeBarRear', box: [binW - 60, 52, 60], y0: skidH + binH - 46, at: [0, 0, -Math.round(binD * 0.5 + 30)], mat: 'steel' },
          { name: 'ScrapDrum', cyl: [170, 145, 480], at: [Math.round(binW * 0.18), skidH + 300, -60], rz: 12, rx: -8, mat: 'rust' },
        ],
      },
      {
        id: 'DumpsterLid',
        mass: 13,
        solids: [
          { name: 'RibbedFlipLid', box: [binW - 36, 40, binD + 36], y0: lidY0, at: [0, 0, -12], mat: 'lidPlastic' },
          {
            name: 'LidRidges',
            repeat: { mode: 'linear', count: 4, start: [-Math.round(binW * 0.33), 0, 0], step: [Math.round(binW * 0.22), 0, 0] },
            solid: { name: 'LidRidge', box: [50, 22, binD - 40], y0: lidY0 + 40, at: [0, 0, -12], mat: 'lidPlastic' },
          },
        ],
        joint: {
          parent: 'DumpsterBin',
          kind: 'revolute',
          seam: ['DumpsterLid', 'RibbedFlipLid', ['-z', '-y'], '+y'],
          rangeDeg: [0, 115],
          latchNm: 8.0,
          damping: 1.4,
          breakaway: { forceN: 950, torqueNm: 190 },
        },
      },
    ],
  };

  return {
    baseAssetId: `polyglot_junk_${fam.key}`,
    id: `polyglot_junk_${fam.key}_v${String(varIdx + 1).padStart(2, '0')}`,
    domain: 'junk',
    category: 'polyglot_roadside_junk',
    brief: `Roadside ${fam.label} (${binW}x${lidY0 + 62}x${binD} mm class) built with hollowBox steel tub, fork pockets, side stiffening ribs, interior scrap drum, and breakaway revolute flip lid.`,
    recipe,
  };
}

function makeParametricFoliage(subIdx, varIdx) {
  const subFamilies = [
    { key: 'alpine_pine', label: 'golden-angle phyllotaxis alpine pine tree', leafA: '#2d6e3e', leafB: '#3d884f' },
    { key: 'boreal_spruce', label: 'layered boreal blue-spruce conifer', leafA: '#265c58', leafB: '#357a74' },
    { key: 'coastal_cypress', label: 'tapered coastal cypress spire tree', leafA: '#356636', leafB: '#4a8248' },
    { key: 'autumn_larch', label: 'golden-needle autumn larch tree', leafA: '#b87a24', leafB: '#d69830' },
    { key: 'highland_fir', label: 'dense highland Douglas-fir tree', leafA: '#225434', leafB: '#317046' },
  ];
  const fam = subFamilies[subIdx];

  const trunkH = 1400 + (varIdx % 6) * 210; // 1400..2450 mm
  const crownScale = 0.82 + ((varIdx >> 1) % 6) * 0.1; // 0.82..1.32
  const rootR = Math.round(310 * crownScale);
  const trunkR0 = Math.round(165 * crownScale);
  const trunkR1 = Math.round(88 * crownScale);
  const upperH = Math.round(trunkH * 0.65);
  const lowWhorlY = Math.round(trunkH * 0.76);
  const midWhorlY = lowWhorlY + Math.round(upperH * 0.56);
  const topWhorlY = midWhorlY + Math.round(upperH * 0.48);
  const spireY = topWhorlY + 260;

  const recipe = {
    kolmo: 1,
    name: `PolyglotFoliage_${fam.key}_v${varIdx + 1}`,
    units: 'mm',
    mats: {
      foliageDark: [fam.leafA, 0.8, 0.02],
      foliageBright: [fam.leafB, 0.78, 0.02],
    },
    extras: { domain: 'foliage', archetype: fam.key },
    bodies: [
      {
        id: 'TreeTrunkAndCrown',
        motion: 'fixed',
        friction: 0.85,
        solids: [
          {
            name: 'RootButtress',
            mat: 'bark',
            segs: 10,
            revolve: [[0, 0], [rootR, 0], [Math.round(rootR * 0.64), 260], [trunkR0, 460], [0, 460]],
          },
          { name: 'TaperedTrunk', cap: [trunkR0, trunkR1, trunkH], y0: 240, mat: 'bark' },
          { name: 'UpperSpireTrunk', cyl: [trunkR1, Math.max(32, Math.round(trunkR1 * 0.45)), upperH], y0: 240 + trunkH + 80, mat: 'bark' },
          { name: 'BoughL', cyl: [62, 30, Math.round(640 * crownScale)], at: [-Math.round(210 * crownScale), lowWhorlY + 140, 50], rz: 52, mat: 'bark' },
          { name: 'BoughR', cyl: [62, 30, Math.round(640 * crownScale)], at: [Math.round(210 * crownScale), lowWhorlY + 260, -50], rz: -52, mat: 'bark' },
          {
            repeat: { mode: 'phyllotaxis', count: 8 + (varIdx % 4), r: Math.round(580 * crownScale), angleDeg: 137.508, at: [0, lowWhorlY, 0] },
            solid: {
              name: 'LowerWhorlTuft',
              mat: 'foliageDark',
              segs: 7,
              revolve: [[0, 0], [Math.round(340 * crownScale), 36], [Math.round(260 * crownScale), 240], [Math.round(110 * crownScale), 450], [0, 550]],
            },
          },
          {
            repeat: { mode: 'phyllotaxis', count: 6 + (varIdx % 3), r: Math.round(410 * crownScale), angleDeg: 137.508, at: [0, midWhorlY, 0] },
            solid: {
              name: 'MidWhorlTuft',
              mat: 'foliageBright',
              segs: 7,
              revolve: [[0, 0], [Math.round(290 * crownScale), 32], [Math.round(210 * crownScale), 220], [Math.round(90 * crownScale), 420], [0, 510]],
            },
          },
          {
            repeat: { mode: 'phyllotaxis', count: 5, r: Math.round(220 * crownScale), angleDeg: 137.508, at: [0, topWhorlY, 0] },
            solid: {
              name: 'UpperWhorlTuft',
              mat: 'foliageDark',
              segs: 7,
              revolve: [[0, 0], [Math.round(210 * crownScale), 28], [Math.round(145 * crownScale), 200], [Math.round(56 * crownScale), 380], [0, 460]],
            },
          },
          {
            name: 'LeaderCrownSpire',
            mat: 'foliageBright',
            segs: 8,
            at: [0, spireY, 0],
            revolve: [[0, 0], [Math.round(220 * crownScale), 28], [Math.round(130 * crownScale), 260], [0, 580]],
          },
        ],
      },
    ],
  };

  return {
    baseAssetId: `polyglot_foliage_${fam.key}`,
    id: `polyglot_foliage_${fam.key}_v${String(varIdx + 1).padStart(2, '0')}`,
    domain: 'foliage',
    category: 'polyglot_foliage',
    brief: `Grounded ${fam.label} (~${spireY + 580} mm tall) using TaperedCapsule trunk, TaperedCylinder upper spire & boughs, and 3 golden-angle (137.508 deg) phyllotaxis foliage whorls.`,
    recipe,
  };
}

async function buildPolyglotVariants(variantsPerSubArchetype = 32) {
  const polyModUrl = pathToFileURL(path.join(SWARM_TOOLS, 'polyglot_khr3_proto.mjs')).href;
  const { PROTOTYPE_RECIPES } = await import(polyModUrl);
  const items = [];

  // 1. Canonical 6 polyglot domain archetypes
  for (const proto of PROTOTYPE_RECIPES) {
    const raw = typeof proto.source === 'function' ? proto.source() : parseKolmoRecipe(proto.source);
    const fmt = proto.format === 'JSON' ? 'kolmo-v1-json' : 'kolmo-v1-yaml';
    items.push({
      id: `polyglot_${proto.slug}`,
      baseAssetId: `polyglot_${proto.slug}`,
      source: 'polyglot_archetype',
      domain: proto.domain,
      category: `polyglot_${proto.domain}`,
      brief: `Canonical kolmo/v1 ${proto.domain} archetype (${raw.name}) with full KHR_implicit_shapes colliders, articulated joints, and domain sockets.`,
      completionFormat: fmt,
      kolmoRecipe: roundNums(raw, 4),
      expectedMinYMm: 0,
    });
  }

  // 2. Parametric integer-mm variations across all 6 domains (5 sub-archetypes × 32 variants × 6 domains = 960 variants)
  const builders = [
    makeParametricCar,
    makeParametricLauncher,
    makeParametricBoat,
    makeParametricHeli,
    makeParametricJunk,
    makeParametricFoliage,
  ];
  for (const fn of builders) {
    for (let subIdx = 0; subIdx < 5; subIdx++) {
      for (let vIdx = 0; vIdx < variantsPerSubArchetype; vIdx++) {
        const built = fn(subIdx, vIdx);
        // Alternate 75% kolmo/v1 YAML and 25% kolmo/v1 JSON so SFT teaches both compact surfaces cleanly
        const fmt = vIdx % 4 === 3 ? 'kolmo-v1-json' : 'kolmo-v1-yaml';
        items.push({
          id: built.id,
          baseAssetId: built.baseAssetId,
          source: 'polyglot_parametric',
          domain: built.domain,
          category: built.category,
          brief: built.brief,
          completionFormat: fmt,
          kolmoRecipe: roundNums(built.recipe, 4),
          expectedMinYMm: 0,
        });
      }
    }
  }
  return items;
}

// ============================================================================
// 5. Format ChatML Row After Passing `@khr3/cad@0.31.0` + `validateKhrGlb()`
// ============================================================================

function buildChatMlRow(candidate, verifyReport, completionText) {
  const socketIds = collectSocketIds(candidate.kolmoRecipe ?? candidate.doc);
  const [wMm, hMm, dMm] = verifyReport.boundsMm;

  let systemContent;
  let formatLabel;
  let fencedCompletion;
  if (candidate.completionFormat === 'kolmo-v1-yaml') {
    systemContent = SYSTEM_PROMPT_KOLMO_YAML;
    formatLabel = 'kolmo/v1 YAML (integer mm)';
    fencedCompletion = `\`\`\`yaml\n${completionText}\n\`\`\``;
  } else if (candidate.completionFormat === 'kolmo-v1-json') {
    systemContent = SYSTEM_PROMPT_KOLMO_JSON;
    formatLabel = 'kolmo/v1 JSON (integer mm)';
    fencedCompletion = `\`\`\`json\n${completionText}\n\`\`\``;
  } else {
    systemContent = SYSTEM_PROMPT_KHR_CAD_JSON;
    formatLabel = '@khr3/cad KhrCadDocument JSON (SI m)';
    fencedCompletion = `\`\`\`json\n${completionText}\n\`\`\``;
  }

  const socketsLine =
    socketIds.length > 0
      ? `Sockets: ${socketIds.join(', ')}`
      : 'Sockets: none';

  const userContent = [
    `Asset ID: \`${candidate.id}\``,
    `Domain: ${candidate.domain} (${candidate.category})`,
    `Brief: ${candidate.brief}`,
    `Target envelope [W, H, D] (mm): [${wMm}, ${hMm}, ${dMm}] (minY = ${Math.round(verifyReport.minYMm)} mm)`,
    `Physics contract: ${verifyReport.bodies} rigid body/bodies, ${verifyReport.joints} articulated joint(s), 0 trimesh colliders`,
    socketsLine,
    `Output format: ${formatLabel}`,
  ].join('\n');

  return {
    id: candidate.id,
    baseAssetId: candidate.baseAssetId,
    source: candidate.source,
    domain: candidate.domain,
    category: candidate.category,
    completionFormat: candidate.completionFormat,
    reward: 1.0,
    boundsMm: verifyReport.boundsMm,
    minYMm: verifyReport.minYMm,
    triangles: verifyReport.triangles,
    bodies: verifyReport.bodies,
    colliders: verifyReport.colliders,
    implicitColliders: verifyReport.implicitColliders,
    convexHullColliders: verifyReport.convexHullColliders,
    trimeshColliders: 0,
    joints: verifyReport.joints,
    sockets: socketIds,
    messages: [
      { role: 'system', content: systemContent },
      { role: 'user', content: userContent },
      { role: 'assistant', content: fencedCompletion },
    ],
  };
}

// ============================================================================
// 6. Main Pipeline
// ============================================================================

async function main() {
  const forceSand3d = process.argv.includes('--refresh-sand3d');
  await fs.mkdir(OUT_DIR, { recursive: true });

  const tStart = performance.now();
  const { report: sand3dReport, items: sand3dItems } = await ensureSand3dBatchCache(forceSand3d);
  const salvagedItems = await loadSalvagedVehiclesAndArmory();
  const rustC12Items = await buildRustC12Variants();
  const polyglotItems = await buildPolyglotVariants(32);

  // Deduplicate across all 4 sources by `id` (preferring salvaged 27 vehicles/armory over raw sand3d)
  const candidates = [];
  const seenIds = new Set();
  let sand3dUpgradedToSalvaged = 0;

  for (const it of salvagedItems) {
    seenIds.add(it.id);
    candidates.push(it);
  }
  for (const it of sand3dItems) {
    if (seenIds.has(it.id)) {
      sand3dUpgradedToSalvaged += 1;
      continue;
    }
    seenIds.add(it.id);
    candidates.push({
      id: it.id,
      baseAssetId: it.baseAssetId,
      source: `cubicwave_${it.corpus.replace(/[\\/]/g, '_')}`,
      domain: it.domain,
      category: it.category,
      brief: it.brief,
      completionFormat: 'khr-cad-json',
      doc: it.doc,
    });
  }
  for (const it of rustC12Items) {
    if (seenIds.has(it.id)) throw new Error(`Unexpected ID collision on ${it.id}`);
    seenIds.add(it.id);
    candidates.push(it);
  }
  for (const it of polyglotItems) {
    if (seenIds.has(it.id)) throw new Error(`Unexpected ID collision on ${it.id}`);
    seenIds.add(it.id);
    candidates.push(it);
  }

  console.log(
    `[2/5] Assembled ${candidates.length} deduplicated candidate rows ` +
      `(salvaged=${salvagedItems.length}, cubicwave_sand3d=${sand3dItems.length - sand3dUpgradedToSalvaged} [${sand3dUpgradedToSalvaged} upgraded to salvaged], ` +
      `rust_c12=${rustC12Items.length}, polyglot=${polyglotItems.length}).`,
  );

  // JIT warm compileCadDocument + toGlb + validateKhrGlb
  if (candidates.length > 0) {
    const firstPayload = candidates[0].kolmoRecipe ?? candidates[0].doc;
    await verifyCadDocument(firstPayload, {
      allowAnyMinY: true,
      allowMultiIsland: true,
      skipZFightCheck: true,
      allowDuplicateTriangles: true,
      maxTriangles: 80000,
    });
  }

  console.log('[3/5] Running @khr3/cad@0.31.0 compileCadDocument() + analyzeGeometry() + toGlb(true) + validateKhrGlb() across all candidates...');
  const tVerify0 = performance.now();
  const verifiedRows = [];
  const quarantinedVerify = [];
  const bySourceCounts = {};
  const byDomainCounts = {};
  const byFormatCounts = {};

  let totalImplicitColliders = 0;
  let totalConvexHullColliders = 0;
  let totalJoints = 0;
  let totalTriangles = 0;
  let totalGlbBytes = 0;

  for (let idx = 0; idx < candidates.length; idx++) {
    const cand = candidates[idx];
    let completionText;
    if (cand.completionFormat === 'kolmo-v1-yaml') {
      completionText = serializeKolmoYaml(cand.kolmoRecipe);
    } else if (cand.completionFormat === 'kolmo-v1-json') {
      completionText = JSON.stringify(cand.kolmoRecipe);
    } else {
      completionText = JSON.stringify(cand.doc);
    }

    const isStrictSynthetic =
      cand.source === 'rust_c12_kit' ||
      cand.source === 'polyglot_archetype' ||
      cand.source === 'polyglot_parametric';

    const rep = await verifyCadDocument(completionText, {
      ...(isStrictSynthetic && cand.expectedMinYMm !== undefined
        ? { expectedMinYMm: cand.expectedMinYMm, minYToleranceMm: 2.0 }
        : { allowAnyMinY: true }),
      islandToleranceM: cand.source === 'rust_c12_kit' ? 0.0045 : 0.0035,
      allowMultiIsland: !isStrictSynthetic,
      skipZFightCheck: !isStrictSynthetic || cand.source === 'rust_c12_kit',
      allowDuplicateTriangles: true,
      maxTriangles: 80000,
    });

    bySourceCounts[cand.source] ??= { attempted: 0, verifiedOk: 0, quarantined: 0 };
    bySourceCounts[cand.source].attempted += 1;

    if (!rep.ok || rep.trimeshColliders > 0 || rep.bodies === 0 || rep.colliders === 0) {
      bySourceCounts[cand.source].quarantined += 1;
      quarantinedVerify.push({
        id: cand.id,
        baseAssetId: cand.baseAssetId,
        source: cand.source,
        domain: cand.domain,
        issues: rep.issues,
      });
      continue;
    }

    bySourceCounts[cand.source].verifiedOk += 1;
    byDomainCounts[cand.domain] = (byDomainCounts[cand.domain] ?? 0) + 1;
    byFormatCounts[cand.completionFormat] = (byFormatCounts[cand.completionFormat] ?? 0) + 1;

    totalImplicitColliders += rep.implicitColliders;
    totalConvexHullColliders += rep.convexHullColliders;
    totalJoints += rep.joints;
    totalTriangles += rep.triangles;
    totalGlbBytes += rep.glbBytes;

    verifiedRows.push(buildChatMlRow(cand, rep, completionText));

    if ((idx + 1) % 500 === 0 || idx + 1 === candidates.length) {
      const elapsedSec = (performance.now() - tVerify0) / 1000;
      const msPerAsset = (elapsedSec * 1000) / (idx + 1);
      console.log(
        `  [${idx + 1}/${candidates.length}] verified=${verifiedRows.length}, quarantined=${quarantinedVerify.length} (${msPerAsset.toFixed(2)} ms/asset)`,
      );
    }
  }

  const verifyWallSec = (performance.now() - tVerify0) / 1000;
  const avgVerifyMs = (verifyWallSec * 1000) / Math.max(1, candidates.length);

  // 4. Stratified zero-leakage train/valid split grouped strictly by `baseAssetId`!
  console.log('[4/5] Performing stratified zero-leakage train/valid split by baseAssetId...');
  const groupsByDomain = new Map();
  for (const row of verifiedRows) {
    let domMap = groupsByDomain.get(row.domain);
    if (!domMap) {
      domMap = new Map();
      groupsByDomain.set(row.domain, domMap);
    }
    let arr = domMap.get(row.baseAssetId);
    if (!arr) {
      arr = [];
      domMap.set(row.baseAssetId, arr);
    }
    arr.push(row);
  }

  const trainRows = [];
  const validRows = [];
  const trainBaseIds = new Set();
  const validBaseIds = new Set();

  for (const [domain, domMap] of [...groupsByDomain.entries()].sort((a, b) => a[0].localeCompare(b[0]))) {
    const baseEntries = [...domMap.entries()].sort(
      (a, b) => hashFloat01(`${domain}:${a[0]}`) - hashFloat01(`${domain}:${b[0]}`),
    );
    const targetValidGroups = Math.max(1, Math.round(baseEntries.length * 0.1));
    baseEntries.forEach(([baseId, rows], idx) => {
      if (idx < targetValidGroups && baseEntries.length > 1) {
        validBaseIds.add(baseId);
        validRows.push(...rows);
      } else {
        trainBaseIds.add(baseId);
        trainRows.push(...rows);
      }
    });
  }

  // Hard zero-leakage assertion
  for (const bid of validBaseIds) {
    if (trainBaseIds.has(bid)) {
      throw new Error(`FATAL baseAssetId leakage across splits: ${bid}`);
    }
  }

  const trainPath = path.join(OUT_DIR, 'train.jsonl');
  const validPath = path.join(OUT_DIR, 'valid.jsonl');
  const manifestPath = path.join(OUT_DIR, 'manifest.json');

  await fs.writeFile(trainPath, trainRows.map((r) => JSON.stringify(r)).join('\n') + '\n', 'utf8');
  await fs.writeFile(validPath, validRows.map((r) => JSON.stringify(r)).join('\n') + '\n', 'utf8');

  const totalWallSec = (performance.now() - tStart) / 1000;
  const manifest = {
    generatedAt: new Date().toISOString(),
    khr3Version: '0.31.0',
    schemaFormat: 'kolmo/v1',
    totalVerifiedRows: verifiedRows.length,
    trainRowsCount: trainRows.length,
    validRowsCount: validRows.length,
    uniqueBaseAssetIdsCount: trainBaseIds.size + validBaseIds.size,
    trainBaseAssetIdsCount: trainBaseIds.size,
    validBaseAssetIdsCount: validBaseIds.size,
    baseAssetIdLeakageCount: 0,
    trimeshCollidersCount: 0,
    verifierPassRateOnEmittedSplits: '100.0%',
    throughputMetrics: {
      candidatesEvaluated: candidates.length,
      nodeVerifyWallSeconds: +verifyWallSec.toFixed(3),
      avgCompileAndGlbVerifyMsPerAsset: +avgVerifyMs.toFixed(3),
      assetsVerifiedPerSecond: +(candidates.length / Math.max(1e-6, verifyWallSec)).toFixed(2),
      pythonSand3dLoweringWallSeconds: sand3dReport.wallSeconds,
      totalPipelineWallSeconds: +totalWallSec.toFixed(3),
    },
    physicsAndGeometryTotals: {
      totalTriangles,
      meanTrianglesPerAsset: Math.round(totalTriangles / Math.max(1, verifiedRows.length)),
      totalImplicitColliders,
      totalConvexHullColliders,
      totalTrimeshColliders: 0,
      totalArticulatedJoints: totalJoints,
      articulatedRowsCount: verifiedRows.filter((r) => r.joints > 0).length,
      socketedRowsCount: verifiedRows.filter((r) => r.sockets.length > 0).length,
      totalCompiledGlbMegabytesVerified: +(totalGlbBytes / (1024 * 1024)).toFixed(2),
    },
    sourceBreakdown: {
      cubicWaveSand3dPythonReport: {
        totalProgramsAttempted: sand3dReport.totalCubicWaveProgramsAttempted,
        loweredOkRaw: sand3dReport.totalLoweredOkRaw,
        mirroredDuplicateStemsSkipped: sand3dReport.mirroredDuplicateStemsSkipped,
        upgradedToSalvagedGarageOrArmory: sand3dUpgradedToSalvaged,
        quarantinedCsgCount: sand3dReport.quarantinedCsgCount,
        runtimeErrorCount: sand3dReport.runtimeErrorCount,
        quarantinedOpsBreakdown: sand3dReport.quarantinedOpsBreakdown,
        byCorpus: sand3dReport.byCorpus,
      },
      nodeGlbVerificationBySource: bySourceCounts,
    },
    domainBreakdown: byDomainCounts,
    completionFormatBreakdown: byFormatCounts,
    quarantinedAtNodeGlbGateCount: quarantinedVerify.length,
    quarantinedAtNodeGlbGate: quarantinedVerify,
  };

  await fs.writeFile(manifestPath, JSON.stringify(manifest, null, 2), 'utf8');
  const { quarantinedAtNodeGlbGate: _omit, ...headline } = manifest;
  console.log('[5/5] Wrote data_kolmo_v1/{train.jsonl,valid.jsonl,manifest.json}:');
  console.log(JSON.stringify(headline, null, 2));
}

await main();
