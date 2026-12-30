/**
 * @fileoverview Headless `<5 ms` Node verifier and RLVR / GRPO reward scorer for `@khr3/*@0.31.0`.
 *
 * Supports ALL three authoring formats:
 *   1. Declarative `@khr3/cad@0.31.0` `KhrCadDocument` JSON (`compileCadDocument` -> `compiled.toGlb(true)`)
 *   2. Compact integer-`mm` `kolmo/v1` YAML / JSON recipes (`parseKolmoRecipe` -> `lowerKolmoRecipe` -> `compileCadDocument`)
 *   3. Integer-`mm` JavaScript ESM modules (`export function build(params = {})` -> `{ scene, bodies }`)
 *
 * Verifies:
 * 1. `[1, 1, 1]` unit scales on every node.
 * 2. `analyzeGeometry()` on every visual mesh (finite vertices, positive signed volume, zero degenerate
 *    or duplicate triangles, closed 2-manifold solids).
 * 3. Grounding at `minY === 0` (`±1.5 mm`, custom `expectedMinYMm`, or `allowAnyMinY: true`).
 * 4. Expected `[widthMm, heightMm, depthMm]` envelope accuracy when `expectedBoundsMm` is provided.
 * 5. Spatial AABB connectivity (`islandCount === 1` unless `allowMultiIsland: true`).
 * 6. Zero coplanar Z-fighting overlapping faces across distinct visual meshes (unless `skipZFightCheck: true`).
 * 7. Zero `trimesh` colliders (`convexHull: false`) — requires `KHR_implicit_shapes` or `convexHull: true` cells.
 * 8. Full Khronos `.glb` binary round-trip via `@khr3/core@0.31.0` `createKhrLoaderPlugin({ headlessTextures: true })`,
 *    `readScene()`, and `validateKhrGlb()`.
 */

// Headless Node polyfills required by Three.js GLTFExporter / GLTFLoader binary mode
globalThis.self ??= globalThis;
globalThis.ProgressEvent ??= class ProgressEvent extends Event {
  constructor(type, init = {}) {
    super(type);
    Object.assign(this, init);
  }
};
globalThis.FileReader ??= class HeadlessFileReader extends EventTarget {
  result = null;
  onload = null;
  onloadend = null;
  onerror = null;
  readAsArrayBuffer(blob) {
    blob
      .arrayBuffer()
      .then((buf) => {
        this.result = buf;
        const ev = { target: this };
        this.onload?.(ev);
        this.onloadend?.(ev);
        this.dispatchEvent(new Event('load'));
        this.dispatchEvent(new Event('loadend'));
      })
      .catch((err) => {
        this.onerror?.(err);
        this.dispatchEvent(new Event('error'));
      });
  }
  readAsDataURL(blob) {
    blob
      .arrayBuffer()
      .then((buf) => {
        this.result = `data:${blob.type || 'application/octet-stream'};base64,${Buffer.from(buf).toString('base64')}`;
        const ev = { target: this };
        this.onload?.(ev);
        this.onloadend?.(ev);
        this.dispatchEvent(new Event('load'));
        this.dispatchEvent(new Event('loadend'));
      })
      .catch((err) => {
        this.onerror?.(err);
        this.dispatchEvent(new Event('error'));
      });
  }
};

import fs from 'node:fs/promises';
import Module from 'node:module';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { analyzeGeometry, compileCadDocument } from '@khr3/cad';
import {
  KhrValidationError,
  createKhrLoaderPlugin,
  exportKhrGlb,
  extractColliderBuffers,
  readScene,
} from '@khr3/core';
import { fastAnalyzeAndPatchMesh } from './fast_diag.mjs';
import { lowerKolmoRecipe, parseKolmoRecipe } from './kolmo_v1.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT_DIR = path.resolve(__dirname, '..');
const ESM_COMPAT_URL = pathToFileURL(path.join(__dirname, 'esm_compat.mjs')).href;
const THREE_URL = pathToFileURL(path.join(ROOT_DIR, 'node_modules', 'three', 'build', 'three.module.js')).href;

let HAS_REGISTER_HOOKS = false;
if (typeof Module.registerHooks === 'function') {
  Module.registerHooks({
    resolve(specifier, context, nextResolve) {
      if (
        specifier === '@khr3/cad' &&
        (!context.parentURL || !context.parentURL.endsWith('/esm_compat.mjs'))
      ) {
        return { url: ESM_COMPAT_URL, shortCircuit: true };
      }
      if (specifier === 'three' && context.parentURL?.startsWith('data:')) {
        return { url: THREE_URL, shortCircuit: true };
      }
      return nextResolve(specifier, context);
    },
  });
  HAS_REGISTER_HOOKS = true;
}

const SHARED_GLTF_LOADER = new GLTFLoader();
SHARED_GLTF_LOADER.register(createKhrLoaderPlugin({ headlessTextures: true }));

/**
 * Loads a binary `.glb` buffer in pure headless Node using `@khr3/core@0.31.0`
 * `GLTFLoader` + `createKhrLoaderPlugin({ headlessTextures: true })` + `readScene()`.
 *
 * @param {ArrayBuffer | Uint8Array} glbBytes
 * @returns {Promise<import('@khr3/core').KhrParsedAsset>}
 */
export async function loadKhrGlb(glbBytes) {
  const buf =
    glbBytes instanceof ArrayBuffer
      ? glbBytes
      : glbBytes.buffer.slice(glbBytes.byteOffset, glbBytes.byteOffset + glbBytes.byteLength);
  const gltf = await SHARED_GLTF_LOADER.parseAsync(buf, '');
  const khr = gltf?.userData?.khr ?? readScene(gltf, 'embedded glTF');
  if (!khr) {
    throw new KhrValidationError('loadKhrGlb: missing gltf.userData.khr extension payload');
  }
  return khr;
}

/**
 * Validates a binary `.glb` buffer against Khronos GLB v2 binary headers, `@khr3/core@0.31.0`
 * `KHR_physics_rigid_bodies` + `KHR_implicit_shapes` schema (`readScene`), non-empty visual meshes,
 * non-degenerate `convexHull` collider buffers, and strict `0` `trimesh` colliders.
 *
 * @param {ArrayBuffer | Uint8Array} glbBytes
 */
export async function validateKhrGlb(glbBytes) {
  const u8 = glbBytes instanceof Uint8Array ? glbBytes : new Uint8Array(glbBytes);
  if (u8.byteLength < 20) {
    return { ok: false, issues: ['glb_header_too_short'], khr: null };
  }
  const dv = new DataView(u8.buffer, u8.byteOffset, u8.byteLength);
  const magic = dv.getUint32(0, true);
  const version = dv.getUint32(4, true);
  const declaredLen = dv.getUint32(8, true);
  if (magic !== 0x46546c67 || version !== 2 || declaredLen !== u8.byteLength) {
    return {
      ok: false,
      issues: [`invalid_glb_header: magic=0x${magic.toString(16)} v=${version} len=${declaredLen}/${u8.byteLength}`],
      khr: null,
    };
  }

  const issues = [];
  let khr;
  try {
    khr = await loadKhrGlb(u8);
  } catch (err) {
    return {
      ok: false,
      issues: [`khr_parse_error: ${err instanceof Error ? err.message : String(err)}`],
      khr: null,
    };
  }

  const shapesTable = khr.shapes ?? [];
  let implicitColliders = 0;
  let convexHullColliders = 0;
  let trimeshColliders = 0;

  if (khr.bodies.length === 0) {
    issues.push('no_physics_bodies: reloaded GLB contains 0 rigid bodies');
  }

  for (const body of khr.bodies) {
    const bodyName = body.object?.name || 'unnamed_body';
    if (body.colliders.length === 0) {
      issues.push(`body_missing_colliders: "${bodyName}" has 0 colliders`);
    }
    for (const col of body.colliders) {
      const geo = col.data?.geometry ?? {};
      if (typeof geo.shape === 'number') {
        const sh = shapesTable[geo.shape];
        if (!sh) {
          issues.push(`missing_implicit_shape_index: ${geo.shape} on "${bodyName}"`);
        } else {
          implicitColliders += 1;
        }
      } else if (geo.convexHull === true) {
        convexHullColliders += 1;
        const extracted = extractColliderBuffers(col, khr);
        if (typeof extracted === 'string') {
          issues.push(`invalid_convex_hull: "${bodyName}" (${extracted})`);
        } else if (!extracted || extracted.points.length < 12) {
          issues.push(`degenerate_convex_hull: "${bodyName}" (< 4 vertices)`);
        }
      } else {
        trimeshColliders += 1;
        issues.push(`trimesh_collider_loaded: body "${bodyName}" loaded a trimesh collider`);
      }
    }
  }

  if (implicitColliders + convexHullColliders === 0) {
    issues.push('zero_valid_colliders_in_glb');
  }

  return {
    ok: issues.length === 0,
    khr,
    bodiesCount: khr.bodies.length,
    collidersCount: implicitColliders + convexHullColliders + trimeshColliders,
    implicitColliders,
    convexHullColliders,
    trimeshColliders,
    jointsCount: khr.joints?.length ?? 0,
    issues,
  };
}

function isColliderOnlyNode(obj) {
  let cur = obj;
  while (cur) {
    if (
      cur.userData?.khrColliderOnly === true ||
      cur.userData?.colliderOnly === true ||
      cur.material?.name === 'khrColliderOnly' ||
      cur.material?.name === 'Mat_KhrColliderOnly'
    ) {
      return true;
    }
    cur = cur.parent;
  }
  return false;
}

function boxesTouchOrOverlap(a, b, tolM = 0.0025) {
  return (
    a.min.x <= b.max.x + tolM &&
    a.max.x >= b.min.x - tolM &&
    a.min.y <= b.max.y + tolM &&
    a.max.y >= b.min.y - tolM &&
    a.min.z <= b.max.z + tolM &&
    a.max.z >= b.min.z - tolM
  );
}

function computeConnectedIslands(boxes, tolM = 0.003) {
  const n = boxes.length;
  if (n <= 1) return n;
  const parent = Array.from({ length: n }, (_, i) => i);
  const find = (x) => {
    while (parent[x] !== x) {
      parent[x] = parent[parent[x]];
      x = parent[x];
    }
    return x;
  };
  const unite = (a, b) => {
    const ra = find(a);
    const rb = find(b);
    if (ra !== rb) parent[rb] = ra;
  };
  for (let i = 0; i < n; i++) {
    for (let j = i + 1; j < n; j++) {
      if (boxesTouchOrOverlap(boxes[i], boxes[j], tolM)) {
        unite(i, j);
      }
    }
  }
  const roots = new Set();
  for (let i = 0; i < n; i++) roots.add(find(i));
  return roots.size;
}

function evaluateZFightBuckets(planesByBucket) {
  const issues = [];
  for (const [, patches] of planesByBucket) {
    if (patches.length < 2) continue;
    for (let i = 0; i < patches.length; i++) {
      for (let j = i + 1; j < patches.length; j++) {
        const A = patches[i];
        const B = patches[j];
        if (A.meshIdx === B.meshIdx) continue;
        const ox = Math.min(A.maxX, B.maxX) - Math.max(A.minX, B.minX);
        const oy = Math.min(A.maxY, B.maxY) - Math.max(A.minY, B.minY);
        const oz = Math.min(A.maxZ, B.maxZ) - Math.max(A.minZ, B.minZ);
        if (
          (Math.abs(A.nx ?? 0) < 0.85 && ox <= 0.004) ||
          (Math.abs(A.ny ?? 0) < 0.85 && oy <= 0.004) ||
          (Math.abs(A.nz ?? 0) < 0.85 && oz <= 0.004)
        ) {
          continue;
        }
        const spans = [ox, oy, oz].sort((x, y) => x - y);
        if (spans[0] >= -0.0015 && spans[1] > 0.012 && spans[2] > 0.012) {
          issues.push(
            `coplanar_z_fight: "${A.meshName}" and "${B.meshName}" share same-normal plane with ${(spans[1] * 1000).toFixed(0)}x${(spans[2] * 1000).toFixed(0)} mm overlap`,
          );
          if (issues.length >= 5) return issues;
        }
      }
    }
  }
  return issues;
}

async function auditCompiledSceneAndGlb(scene, produceGlbFn, authoringSpecs, options = {}, t0 = performance.now()) {
  const issues = [];
  let penalty = 0;

  scene.updateMatrixWorld(true);

  const visualMeshes = [];
  const meshBoxes = [];
  const planesByBucket = new Map();
  const totalBox = new THREE.Box3();
  const seenNames = new Set();
  let triangles = 0;

  scene.traverse((obj) => {
    if (obj.name && !options.allowDuplicateNames) {
      if (seenNames.has(obj.name)) {
        issues.push(`duplicate_node_name: "${obj.name}"`);
        penalty += 0.25;
      }
      seenNames.add(obj.name);
    }

    if (
      Math.abs(obj.scale.x - 1) > 1e-6 ||
      Math.abs(obj.scale.y - 1) > 1e-6 ||
      Math.abs(obj.scale.z - 1) > 1e-6
    ) {
      issues.push(
        `non_unit_scale: "${obj.name || obj.type}" has scale [${obj.scale.x}, ${obj.scale.y}, ${obj.scale.z}]`,
      );
      penalty += 0.35;
    }

    if (!obj.isMesh || !obj.geometry) return;
    if (isColliderOnlyNode(obj)) return;

    if (obj.geometry.attributes._cadBary) obj.geometry.deleteAttribute('_cadBary');
    if (obj.geometry.attributes._cadEdge) obj.geometry.deleteAttribute('_cadEdge');

    const mIdx = visualMeshes.push(obj) - 1;
    const fDiag = fastAnalyzeAndPatchMesh(obj, mIdx, planesByBucket);
    triangles += fDiag.triangleCount;

    if (
      !fDiag.finite ||
      fDiag.triangleCount === 0 ||
      fDiag.signedVolume <= 1e-12 ||
      fDiag.boundaryCount > 0 ||
      fDiag.nonManifoldCount > 0 ||
      (!options.allowDuplicateTriangles && fDiag.duplicateCount > 0)
    ) {
      const diag = analyzeGeometry(obj.geometry);
      if (!diag.finite) {
        issues.push(`non_finite_geometry: "${obj.name}"`);
        penalty += 0.5;
      }
      if (diag.triangleCount === 0) {
        issues.push(`empty_geometry: "${obj.name}"`);
        penalty += 0.3;
      }
      if (diag.signedVolume <= 1e-12) {
        issues.push(
          `non_positive_volume: "${obj.name}" signedVolume=${diag.signedVolume.toExponential(2)}`,
        );
        penalty += 0.25;
      }
      if (diag.boundaryEdgeKeys.length > 0) {
        issues.push(
          `open_boundary_edges: "${obj.name}" has ${diag.boundaryEdgeKeys.length} boundary edges`,
        );
        penalty += 0.25;
      }
      if (diag.nonManifoldEdgeKeys.length > 0) {
        issues.push(
          `non_manifold_edges: "${obj.name}" has ${diag.nonManifoldEdgeKeys.length} non-manifold edges`,
        );
        penalty += 0.2;
      }
      if (!options.allowDuplicateTriangles && diag.duplicateTriangleKeys.length > 0) {
        issues.push(
          `duplicate_triangles: "${obj.name}" has ${diag.duplicateTriangleKeys.length} duplicate triangles`,
        );
        penalty += 0.2;
      }
    }

    const pos = obj.geometry.getAttribute('position');
    if (pos && pos.count > 0) {
      if (!obj.geometry.boundingBox) obj.geometry.computeBoundingBox();
      if (obj.geometry.boundingBox && !obj.geometry.boundingBox.isEmpty()) {
        const mBox = obj.geometry.boundingBox.clone().applyMatrix4(obj.matrixWorld);
        meshBoxes.push(mBox);
        totalBox.union(mBox);
      }
    }
  });

  if (visualMeshes.length === 0 || totalBox.isEmpty()) {
    return {
      ok: false,
      reward: 0.05,
      ms: +(performance.now() - t0).toFixed(3),
      triangles: 0,
      bodies: 0,
      colliders: 0,
      implicitColliders: 0,
      convexHullColliders: 0,
      trimeshColliders: 0,
      joints: 0,
      islandCount: 0,
      boundsMm: [0, 0, 0],
      minYMm: 0,
      issues: [...issues, 'empty_scene: zero visual meshes'],
    };
  }

  const maxTriangles = options.maxTriangles ?? 12000;
  if (triangles > maxTriangles) {
    issues.push(`tri_budget_exceeded: ${triangles} > ${maxTriangles}`);
    penalty += 0.2;
  }

  const sizeM = totalBox.getSize(new THREE.Vector3());
  const boundsMm = [
    Math.round(sizeM.x * 1000),
    Math.round(sizeM.y * 1000),
    Math.round(sizeM.z * 1000),
  ];
  const minYMm = +(totalBox.min.y * 1000).toFixed(2);

  if (!options.allowAnyMinY) {
    const expectedMinYMm = options.expectedMinYMm ?? 0;
    const minYTolMm = options.minYToleranceMm ?? 1.5;
    if (Math.abs(minYMm - expectedMinYMm) > minYTolMm) {
      issues.push(
        `grounding_error: minY=${minYMm} mm (expected ${expectedMinYMm} ± ${minYTolMm} mm)`,
      );
      penalty += Math.min(0.4, 0.1 + Math.abs(minYMm - expectedMinYMm) * 0.005);
    }
  }

  if (Array.isArray(options.expectedBoundsMm) && options.expectedBoundsMm.length === 3) {
    const tolRatio = options.boundsToleranceRatio ?? 0.05;
    const actual = options.boundsSortedMatch ? [...boundsMm].sort((a, b) => a - b) : boundsMm;
    const expected = options.boundsSortedMatch
      ? [...options.expectedBoundsMm].sort((a, b) => a - b)
      : options.expectedBoundsMm;

    let maxRelErr = 0;
    for (let k = 0; k < 3; k++) {
      const denom = Math.max(10, expected[k]);
      const relErr = Math.abs(actual[k] - expected[k]) / denom;
      if (relErr > maxRelErr) maxRelErr = relErr;
    }
    if (maxRelErr > tolRatio) {
      issues.push(
        `bounds_mismatch: actual [${boundsMm.join(', ')}] mm vs expected [${options.expectedBoundsMm.join(', ')}] mm (err ${(maxRelErr * 100).toFixed(1)}% > ${(tolRatio * 100).toFixed(1)}%)`,
      );
      penalty += Math.min(0.35, maxRelErr);
    }
  }

  const islandCount = computeConnectedIslands(meshBoxes, options.islandToleranceM ?? 0.0035);
  if (!options.allowMultiIsland && islandCount > 1) {
    issues.push(`floating_islands: ${islandCount} disconnected mesh islands (expected 1)`);
    penalty += Math.min(0.4, (islandCount - 1) * 0.2);
  }

  if (!options.skipZFightCheck) {
    const zFightIssues = evaluateZFightBuckets(planesByBucket);
    if (zFightIssues.length > 0) {
      issues.push(...zFightIssues);
      penalty += Math.min(0.35, zFightIssues.length * 0.15);
    }
  }

  if (Array.isArray(authoringSpecs)) {
    for (const spec of authoringSpecs) {
      if ((spec?.collider?.meshNodeName || spec?.collider?.meshNode) && spec.collider.convexHull !== true) {
        issues.push(
          `trimesh_collider_forbidden: node "${spec.nodeName || spec.node?.name}" uses convexHull=${String(spec.collider.convexHull)}`,
        );
        penalty += 0.5;
      }
    }
  }

  let loadedBodiesCount = 0;
  let loadedCollidersCount = 0;
  let implicitColliders = 0;
  let convexHullColliders = 0;
  let trimeshColliders = 0;
  let loadedJointsCount = 0;
  let glbBytes = 0;

  if (produceGlbFn) {
    try {
      const prevWarn = console.warn;
      let glbBuffer;
      console.warn = (...wArgs) => {
        if (typeof wArgs[0] === 'string' && wArgs[0].startsWith('GLTFExporter:')) return;
        prevWarn(...wArgs);
      };
      try {
        glbBuffer = await produceGlbFn();
      } finally {
        console.warn = prevWarn;
      }
      glbBytes = glbBuffer.byteLength;
      const glbCheck = await validateKhrGlb(glbBuffer);
      loadedBodiesCount = glbCheck.bodiesCount ?? 0;
      loadedCollidersCount = glbCheck.collidersCount ?? 0;
      implicitColliders = glbCheck.implicitColliders ?? 0;
      convexHullColliders = glbCheck.convexHullColliders ?? 0;
      trimeshColliders = glbCheck.trimeshColliders ?? 0;
      loadedJointsCount = glbCheck.jointsCount ?? 0;

      if (!glbCheck.ok) {
        issues.push(...glbCheck.issues);
        penalty += Math.min(0.6, glbCheck.issues.length * 0.25);
      }

      if (glbCheck.khr && Array.isArray(options.requiredJoints) && options.requiredJoints.length > 0) {
        const presentJointNodes = new Set(
          (glbCheck.khr.joints ?? [])
            .flatMap((j) => [j.name, j.first?.object?.name, j.second?.object?.name])
            .filter(Boolean),
        );
        for (const req of options.requiredJoints) {
          if (!presentJointNodes.has(req)) {
            issues.push(`missing_required_joint: "${req}"`);
            penalty += 0.3;
          }
        }
      }
      if (typeof options.expectedJointCount === 'number' && loadedJointsCount !== options.expectedJointCount) {
        issues.push(`joint_count_mismatch: loaded=${loadedJointsCount}, expected=${options.expectedJointCount}`);
        penalty += 0.25;
      }
    } catch (err) {
      issues.push(`glb_roundtrip_error: ${err instanceof Error ? err.message : String(err)}`);
      penalty += 0.6;
    }
  }

  const ok = issues.length === 0;
  const reward = ok ? 1.0 : +Math.max(0, 1.0 - Math.min(0.95, penalty)).toFixed(4);
  const ms = +(performance.now() - t0).toFixed(3);

  return {
    ok,
    reward,
    ms,
    glbBytes,
    triangles,
    bodies: loadedBodiesCount,
    colliders: loadedCollidersCount,
    implicitColliders,
    convexHullColliders,
    trimeshColliders,
    joints: loadedJointsCount,
    islandCount,
    boundsMm,
    minYMm,
    issues,
  };
}

/**
 * Verifies an already-executed `{ scene, bodies }` build result or a module exposing `build(params)`.
 */
export async function verifyCadAsset(target, options = {}) {
  const t0 = performance.now();
  let built;
  try {
    if (typeof target === 'function') {
      built = target(options.params ?? {});
    } else if (target && typeof target.build === 'function') {
      built = target.build(options.params ?? {});
    } else {
      built = target;
    }
  } catch (err) {
    return {
      ok: false,
      reward: 0,
      ms: +(performance.now() - t0).toFixed(3),
      triangles: 0,
      bodies: 0,
      colliders: 0,
      joints: 0,
      islandCount: 0,
      boundsMm: [0, 0, 0],
      minYMm: 0,
      issues: [`build_error: ${err instanceof Error ? err.message : String(err)}`],
    };
  }

  if (!built || typeof built !== 'object' || !built.scene?.isObject3D) {
    return {
      ok: false,
      reward: 0,
      ms: +(performance.now() - t0).toFixed(3),
      triangles: 0,
      bodies: 0,
      colliders: 0,
      joints: 0,
      islandCount: 0,
      boundsMm: [0, 0, 0],
      minYMm: 0,
      issues: ['contract_error: build() must return { scene: THREE.Object3D, bodies: Array }'],
    };
  }

  const { scene, bodies } = built;
  if (!Array.isArray(bodies) || bodies.length === 0) {
    const res = await auditCompiledSceneAndGlb(scene, null, bodies, options, t0);
    res.ok = false;
    res.issues.unshift('contract_error: bodies must be a non-empty KhrExportNodeSpec array');
    res.reward = +Math.max(0, res.reward - 0.6).toFixed(4);
    return res;
  }

  return auditCompiledSceneAndGlb(
    scene,
    () => exportKhrGlb(scene, bodies),
    bodies,
    options,
    t0,
  );
}

/**
 * Verifies a declarative `@khr3/cad@0.31.0` `KhrCadDocument` JSON object OR `kolmo/v1` recipe
 * (`KhrCadDocument` JSON / `kolmo/v1` YAML / `kolmo/v1` JSON) end-to-end via
 * `compileCadDocument()` -> `analyzeGeometry()` -> `compiled.toGlb(true)` -> `validateKhrGlb()`.
 */
export async function verifyCadDocument(docOrRecipe, options = {}) {
  const t0 = performance.now();
  let cadDoc;
  let compiled;
  try {
    const parsed = typeof docOrRecipe === 'string' ? parseKolmoRecipe(docOrRecipe) : docOrRecipe;
    cadDoc = lowerKolmoRecipe(parsed);
    compiled = compileCadDocument(cadDoc, options.params ?? {});
  } catch (err) {
    return {
      ok: false,
      reward: 0.02,
      ms: +(performance.now() - t0).toFixed(3),
      glbBytes: 0,
      triangles: 0,
      bodies: 0,
      colliders: 0,
      implicitColliders: 0,
      convexHullColliders: 0,
      trimeshColliders: 0,
      joints: 0,
      islandCount: 0,
      boundsMm: [0, 0, 0],
      minYMm: 0,
      issues: [`compile_cad_error: ${err instanceof Error ? err.message : String(err)}`],
    };
  }

  const expectedJointCount =
    options.expectedJointCount ?? (cadDoc.bodies ?? []).filter((b) => Boolean(b.joint)).length;

  return auditCompiledSceneAndGlb(
    compiled.scene,
    () => compiled.toGlb(true),
    compiled.specs,
    {
      allowDuplicateNames: options.allowDuplicateNames ?? true,
      allowMultiIsland: options.allowMultiIsland ?? false,
      skipZFightCheck: options.skipZFightCheck ?? false,
      expectedJointCount,
      ...options,
    },
    t0,
  );
}

/**
 * Loads and verifies a `.mjs`, `.json`, `.yaml`, or `.yml` CAD file on disk.
 */
export async function verifyCadFile(filePath, options = {}) {
  const abs = path.resolve(filePath);
  if (/\.(json|ya?ml)$/i.test(abs)) {
    const raw = await fs.readFile(abs, 'utf8');
    return verifyCadDocument(raw, options);
  }
  if (!HAS_REGISTER_HOOKS) {
    const raw = await fs.readFile(abs, 'utf8');
    return verifyCadCodeString(raw, options);
  }
  const url = `${pathToFileURL(abs).href}?t=${Date.now()}_${Math.random().toString(36).slice(2, 7)}`;
  const mod = await import(url);
  return verifyCadAsset(mod, options);
}

/**
 * Verifies raw generated completion string (`ESM` JavaScript, `KhrCadDocument` JSON, or `kolmo/v1` YAML/JSON)
 * for SFT dataset validation and online RLVR / GRPO reward scoring.
 */
export async function verifyCadCodeString(rawText, options = {}) {
  let code = String(rawText ?? '').trim();
  const fenceMatch = code.match(/```(?:javascript|json|js|mjs|yaml|yml|kolmo)?\b\s*([\s\S]*?)```/i);
  if (fenceMatch) code = fenceMatch[1].trim();

  // Auto-detect declarative KhrCadDocument JSON or kolmo/v1 YAML
  const looksDeclarative =
    code.startsWith('{') ||
    /^kolmo\s*:\s*1\b/m.test(code) ||
    (/^(?:name|bodies)\s*:/m.test(code) && !code.includes('export function'));

  if (looksDeclarative) {
    return verifyCadDocument(code, options);
  }

  let syntaxBonus = 0;
  if (code.includes('export function build')) syntaxBonus += 0.03;
  if (code.includes('@khr3/cad')) syntaxBonus += 0.02;

  if (HAS_REGISTER_HOOKS) {
    try {
      const b64 = Buffer.from(code, 'utf8').toString('base64');
      const mod = await import(`data:text/javascript;base64,${b64}`);
      const res = await verifyCadAsset(mod, options);
      if (!res.ok && res.reward === 0 && syntaxBonus > 0) {
        res.reward = syntaxBonus;
      }
      return res;
    } catch (err) {
      return {
        ok: false,
        reward: syntaxBonus,
        ms: 0,
        triangles: 0,
        bodies: 0,
        colliders: 0,
        joints: 0,
        islandCount: 0,
        boundsMm: [0, 0, 0],
        minYMm: 0,
        issues: [`import_error: ${err instanceof Error ? err.message : String(err)}`],
      };
    }
  }

  const patched = code
    .replace(/from\s+['"]@khr3\/cad['"]/g, `from '${ESM_COMPAT_URL}'`)
    .replace(/from\s+['"]three['"]/g, `from '${THREE_URL}'`);

  const tmpDir = path.join(ROOT_DIR, '.tmp_verify');
  await fs.mkdir(tmpDir, { recursive: true });
  const tmpFile = path.join(
    tmpDir,
    `cand_${process.pid}_${Date.now()}_${Math.random().toString(36).slice(2, 8)}.mjs`,
  );
  try {
    await fs.writeFile(tmpFile, patched, 'utf8');
    const url = `${pathToFileURL(tmpFile).href}?t=${Date.now()}`;
    const mod = await import(url);
    const res = await verifyCadAsset(mod, options);
    if (!res.ok && res.reward === 0 && syntaxBonus > 0) {
      res.reward = syntaxBonus;
    }
    return res;
  } catch (err) {
    return {
      ok: false,
      reward: syntaxBonus,
      ms: 0,
      triangles: 0,
      bodies: 0,
      colliders: 0,
      joints: 0,
      islandCount: 0,
      boundsMm: [0, 0, 0],
      minYMm: 0,
      issues: [`import_error: ${err instanceof Error ? err.message : String(err)}`],
    };
  } finally {
    await fs.unlink(tmpFile).catch(() => {});
  }
}

// CLI mode for fast subprocess RLVR batch scoring (`node src/verify.mjs --stdin` or `node src/verify.mjs path/to/prog`)
if (import.meta.url === pathToFileURL(process.argv[1] || '').href) {
  const args = process.argv.slice(2);
  if (args.includes('--stdin')) {
    const chunks = [];
    for await (const chunk of process.stdin) chunks.push(chunk);
    const input = Buffer.concat(chunks).toString('utf8').trim();
    const lines = input.split('\n').map((l) => l.trim()).filter(Boolean);
    let isJsonlBatch = false;
    if (lines.length > 0 && lines[0].startsWith('{')) {
      try {
        const probe = JSON.parse(lines[0]);
        if (probe && typeof probe === 'object' && ('code' in probe || 'doc' in probe)) {
          isJsonlBatch = true;
        }
      } catch {
        isJsonlBatch = false;
      }
    }
    if (isJsonlBatch) {
      const results = [];
      for (const line of lines) {
        const item = JSON.parse(line);
        if (item.doc) {
          results.push(await verifyCadDocument(item.doc, item.options ?? {}));
        } else {
          results.push(await verifyCadCodeString(item.code, item.options ?? {}));
        }
      }
      process.stdout.write(results.map((r) => JSON.stringify(r)).join('\n') + '\n');
    } else {
      const res = await verifyCadCodeString(input);
      process.stdout.write(JSON.stringify(res) + '\n');
    }
  } else if (args[0]) {
    const res = await verifyCadFile(args[0]);
    console.log(JSON.stringify(res, null, 2));
    process.exitCode = res.ok ? 0 : 1;
  }
}
