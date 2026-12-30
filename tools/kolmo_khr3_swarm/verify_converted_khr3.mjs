#!/usr/bin/env node
/**
 * @fileoverview Batch compiler & round-trip physics GLB verifier (`D:\AI\kolmo_swarm\verify_converted_khr3.mjs`)
 * for `KhrCadDocument` JSONs produced by `D:\AI\kolmo_swarm\sand3d_to_khr3.py`.
 *
 * Imports `D:\khr3\packages\cad\dist\index.js` (`@khr3/cad@0.30.0`) and
 * `D:\khr3\packages\core\dist\index.js` (`@khr3/core@0.30.0`) directly:
 * 1. Compiles each `KhrCadDocument` via `compileCadDocument(doc)`.
 * 2. Audits every visual mesh via `analyzeGeometry(mesh.geometry)` (finite coordinates,
 *    positive signed volume, closed 2-manifold edges, zero open boundary edges, unit `[1,1,1]` scale).
 * 3. Exports real Khronos `.glb` binaries via `compiled.toGlb(true)` to
 *    `D:\AI\kolmo_swarm\converted_khr3_glbs\`.
 * 4. Verifies full round-trip `loadKhrGlb` (`GLTFLoader` + `createKhrLoaderPlugin({ headlessTextures: true })`),
 *    checking non-empty visual meshes, `KHR_implicit_shapes` & `convexHull` colliders (zero `trimesh`!),
 *    `KHR_physics_rigid_bodies` rigid bodies & articulated joints, sockets, and triangle counts.
 */

// Headless Node polyfills required by Three.js GLTFExporter / GLTFLoader
globalThis.self ??= globalThis;
globalThis.ProgressEvent ??= class ProgressEvent extends Event {
  constructor(type, init = {}) {
    super(type);
    Object.assign(this, init);
  }
};
globalThis.FileReader ??= class HeadlessFileReader extends EventTarget {
  result = null;
  onloadend = null;
  onerror = null;
  readAsArrayBuffer(blob) {
    blob
      .arrayBuffer()
      .then((buf) => {
        this.result = buf;
        this.onloadend?.({ target: this });
        this.dispatchEvent(new Event("loadend"));
      })
      .catch((err) => {
        this.onerror?.(err);
        this.dispatchEvent(new Event("error"));
      });
  }
};

import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";

import { analyzeGeometry, compileCadDocument } from "file:///D:/khr3/packages/cad/dist/index.js";
import { createKhrLoaderPlugin } from "file:///D:/khr3/packages/core/dist/index.js";
import * as THREE from "file:///D:/khr3/node_modules/three/build/three.module.js";
import { GLTFLoader } from "file:///D:/khr3/node_modules/three/examples/jsm/loaders/GLTFLoader.js";

const SHARED_LOADER = new GLTFLoader();
SHARED_LOADER.register(createKhrLoaderPlugin({ headlessTextures: true }));

/**
 * Headless round-trip loader returning `{ gltf, khr }` (`KhrParsedAsset` from `@khr3/core@0.30.0`).
 * @param {ArrayBuffer | Uint8Array} glbBytes
 */
export async function loadKhrGlb(glbBytes) {
  const buf =
    glbBytes instanceof ArrayBuffer
      ? glbBytes
      : glbBytes.buffer.slice(glbBytes.byteOffset, glbBytes.byteOffset + glbBytes.byteLength);
  const gltf = await SHARED_LOADER.parseAsync(buf, "");
  if (!gltf?.userData?.khr) {
    throw new Error("loadKhrGlb: missing gltf.userData.khr extension payload");
  }
  return { gltf, khr: gltf.userData.khr };
}

function isColliderOnly(obj) {
  let cur = obj;
  while (cur) {
    if (cur.userData?.khrColliderOnly === true || cur.userData?.colliderOnly === true) {
      return true;
    }
    cur = cur.parent;
  }
  return false;
}

/**
 * Compiles one `KhrCadDocument`, writes `.glb`, and verifies geometry + `loadKhrGlb` round-trip.
 */
export async function compileAndVerifyDocument(doc, outGlbPath) {
  const t0 = performance.now();
  const issues = [];

  let compiled;
  try {
    compiled = compileCadDocument(doc);
  } catch (err) {
    return {
      ok: false,
      compileMs: +(performance.now() - t0).toFixed(3),
      totalMs: +(performance.now() - t0).toFixed(3),
      issues: [`compile_error: ${err instanceof Error ? err.message : String(err)}`],
    };
  }
  const tCompile = performance.now();

  compiled.scene.updateMatrixWorld(true);
  let visualMeshes = 0;
  let triangles = 0;
  let nonManifoldMeshes = 0;
  let openBoundaryMeshes = 0;
  const totalBox = new THREE.Box3();

  compiled.scene.traverse((obj) => {
    if (
      Math.abs(obj.scale.x - 1) > 1e-6 ||
      Math.abs(obj.scale.y - 1) > 1e-6 ||
      Math.abs(obj.scale.z - 1) > 1e-6
    ) {
      issues.push(`non_unit_scale:${obj.name}`);
    }
    if (!obj.isMesh || !obj.geometry || isColliderOnly(obj)) return;
    visualMeshes += 1;
    const diag = analyzeGeometry(obj.geometry);
    triangles += diag.triangleCount;
    if (!diag.finite) issues.push(`non_finite_mesh:${obj.name}`);
    if (diag.triangleCount === 0) issues.push(`empty_mesh:${obj.name}`);
    if (diag.signedVolume <= 1e-13) issues.push(`non_positive_volume:${obj.name}`);
    if (diag.boundaryEdgeKeys.length > 0) {
      openBoundaryMeshes += 1;
      issues.push(`open_boundary_edges:${obj.name}(${diag.boundaryEdgeKeys.length})`);
    }
    if (diag.nonManifoldEdgeKeys.length > 0) {
      nonManifoldMeshes += 1;
      issues.push(`non_manifold_edges:${obj.name}(${diag.nonManifoldEdgeKeys.length})`);
    }
    if (!obj.geometry.boundingBox) obj.geometry.computeBoundingBox();
    if (obj.geometry.boundingBox && !obj.geometry.boundingBox.isEmpty()) {
      totalBox.union(obj.geometry.boundingBox.clone().applyMatrix4(obj.matrixWorld));
    }
  });

  if (visualMeshes === 0 || triangles === 0) {
    issues.push("zero_visual_meshes");
  }

  let glbBytes = 0;
  let loadedBodies = 0;
  let implicitColliders = 0;
  let convexHullColliders = 0;
  let trimeshColliders = 0;
  let loadedJoints = 0;
  const implicitShapeTypes = {};

  try {
    const glbBuf = await compiled.toGlb(true);
    glbBytes = glbBuf.byteLength;
    if (outGlbPath) {
      await fs.writeFile(outGlbPath, new Uint8Array(glbBuf));
    }

    const { gltf, khr } = await loadKhrGlb(glbBuf);
    let roundtripMeshes = 0;
    gltf.scene.traverse((o) => {
      if (o.isMesh && !isColliderOnly(o)) roundtripMeshes += 1;
    });
    if (roundtripMeshes === 0) {
      issues.push("roundtrip_zero_visual_meshes");
    }

    loadedBodies = khr.bodies.length;
    loadedJoints = khr.joints.length;
    const expectedJoints = (doc.bodies ?? []).filter((b) => Boolean(b.joint)).length;
    if (loadedJoints !== expectedJoints) {
      issues.push(`joint_count_mismatch:loaded=${loadedJoints},expected=${expectedJoints}`);
    }

    const shapesTable = khr.shapes ?? [];
    for (const body of khr.bodies) {
      for (const col of body.colliders) {
        const g = col.data.geometry;
        if (typeof g.shape === "number") {
          implicitColliders += 1;
          const st = shapesTable[g.shape]?.type ?? "unknown";
          implicitShapeTypes[st] = (implicitShapeTypes[st] ?? 0) + 1;
        } else if (g.convexHull === true) {
          convexHullColliders += 1;
        } else {
          trimeshColliders += 1;
          issues.push(`trimesh_collider_on_body:${body.object?.name ?? "unknown"}`);
        }
      }
    }

    if (implicitColliders + convexHullColliders === 0) {
      issues.push("zero_colliders_in_glb");
    }
  } catch (err) {
    issues.push(`glb_roundtrip_error: ${err instanceof Error ? err.message : String(err)}`);
  }

  const sizeM = totalBox.isEmpty() ? new THREE.Vector3() : totalBox.getSize(new THREE.Vector3());
  const boundsMm = [
    Math.round(sizeM.x * 1000),
    Math.round(sizeM.y * 1000),
    Math.round(sizeM.z * 1000),
  ];
  const minYMm = totalBox.isEmpty() ? 0 : +(totalBox.min.y * 1000).toFixed(2);
  const totalMs = +(performance.now() - t0).toFixed(3);

  return {
    ok: issues.length === 0,
    compileMs: +(tCompile - t0).toFixed(3),
    totalMs,
    glbBytes,
    visualMeshes,
    triangles,
    openBoundaryMeshes,
    nonManifoldMeshes,
    bodies: loadedBodies,
    implicitColliders,
    convexHullColliders,
    trimeshColliders,
    implicitShapeTypes,
    joints: loadedJoints,
    sockets: (doc.sockets ?? []).length,
    boundsMm,
    minYMm,
    issues,
  };
}

async function main() {
  const args = process.argv.slice(2);
  const inDir = args[0] || "D:\\AI\\kolmo_swarm\\converted_cad_docs";
  const outGlbDir = args[1] || "D:\\AI\\kolmo_swarm\\converted_khr3_glbs";
  const reportPath = args[2] || path.join(outGlbDir, "verification_report.json");

  await fs.mkdir(outGlbDir, { recursive: true });
  for (const oldFile of await fs.readdir(outGlbDir)) {
    if (oldFile.endsWith(".glb")) {
      await fs.unlink(path.join(outGlbDir, oldFile));
    }
  }
  const manifestPath = path.join(inDir, "conversion_manifest.json");
  let entries = [];
  let pythonManifest = null;

  try {
    pythonManifest = JSON.parse(await fs.readFile(manifestPath, "utf8"));
    entries = pythonManifest.items.filter((x) => x.ok && x.doc_path);
  } catch {
    const files = (await fs.readdir(inDir)).filter((f) => f.endsWith(".cad.json")).sort();
    entries = files.map((f) => ({
      id: f.replace(/\.cad\.json$/, ""),
      corpus: "dir",
      doc_path: path.join(inDir, f),
    }));
  }

  // Warmup Three.js / GLTFExporter / GLTFLoader once
  if (entries.length > 0) {
    const warmDoc = JSON.parse(await fs.readFile(entries[0].doc_path, "utf8"));
    await compileAndVerifyDocument(warmDoc, null);
  }

  const tBatch0 = performance.now();
  const results = [];
  const byCorpus = {};
  const shapeTotals = {};
  let totalGlbBytes = 0;
  let totalTriangles = 0;
  let totalImplicit = 0;
  let totalHulls = 0;
  let totalJoints = 0;

  for (const item of entries) {
    const doc = JSON.parse(await fs.readFile(item.doc_path, "utf8"));
    const outGlb = path.join(outGlbDir, `${item.id}.glb`);
    const res = await compileAndVerifyDocument(doc, outGlb);
    const corpus = item.corpus || "unknown";
    byCorpus[corpus] ??= { attempted_python: 0, quarantined_csg: 0, runtime_error: 0, compiled_cad: 0, verified_glb_ok: 0 };
    byCorpus[corpus].compiled_cad += 1;
    if (res.ok) {
      byCorpus[corpus].verified_glb_ok += 1;
      totalGlbBytes += res.glbBytes;
      totalTriangles += res.triangles;
      totalImplicit += res.implicitColliders;
      totalHulls += res.convexHullColliders;
      totalJoints += res.joints;
      for (const [k, v] of Object.entries(res.implicitShapeTypes)) {
        shapeTotals[k] = (shapeTotals[k] ?? 0) + v;
      }
    }
    results.push({
      id: item.id,
      corpus,
      glbPath: res.ok ? outGlb : null,
      pythonMs: item.total_ms ?? null,
      ...res,
    });
  }

  const quarantinedItems = [];
  if (pythonManifest) {
    for (const item of pythonManifest.items) {
      const c = item.corpus || "unknown";
      byCorpus[c] ??= { attempted_python: 0, quarantined_csg: 0, runtime_error: 0, compiled_cad: 0, verified_glb_ok: 0 };
      byCorpus[c].attempted_python += 1;
      if (item.status === "quarantined_csg") {
        byCorpus[c].quarantined_csg += 1;
        quarantinedItems.push({
          id: item.id,
          corpus: c,
          status: "quarantined_csg",
          quarantined_ops: item.quarantined_ops ?? [],
          reason: item.error,
        });
      } else if (!item.ok) {
        byCorpus[c].runtime_error += 1;
      }
    }
  }

  const wallSec = (performance.now() - tBatch0) / 1000;
  const verifiedOk = results.filter((r) => r.ok).length;
  const totalAttempted = pythonManifest ? pythonManifest.total_programs : entries.length;
  const compileTimes = results.map((r) => r.compileMs).sort((a, b) => a - b);
  const fullTimes = results.map((r) => r.totalMs).sort((a, b) => a - b);
  const trisSorted = results.filter((r) => r.ok).map((r) => r.triangles).sort((a, b) => a - b);

  const summary = {
    total_programs_attempted: totalAttempted,
    python_lowered_ok: entries.length,
    quarantined_csg_count: quarantinedItems.length,
    quarantined_ops_breakdown: pythonManifest?.quarantined_ops_breakdown ?? {},
    glb_roundtrip_verified_ok: verifiedOk,
    end_to_end_pass_rate_pct: +((100 * verifiedOk) / Math.max(1, totalAttempted)).toFixed(2),
    non_quarantined_pass_rate_pct: +((100 * verifiedOk) / Math.max(1, totalAttempted - quarantinedItems.length)).toFixed(2),
    cad_to_glb_pass_rate_pct: +((100 * verifiedOk) / Math.max(1, entries.length)).toFixed(2),
    node_wall_seconds: +wallSec.toFixed(3),
    node_throughput_glbs_per_sec: +(entries.length / Math.max(1e-6, wallSec)).toFixed(2),
    median_compile_cad_ms: compileTimes[Math.floor(compileTimes.length * 0.5)] ?? 0,
    median_full_glb_roundtrip_ms: fullTimes[Math.floor(fullTimes.length * 0.5)] ?? 0,
    mean_triangles: verifiedOk ? Math.round(totalTriangles / verifiedOk) : 0,
    median_triangles: trisSorted[Math.floor(trisSorted.length * 0.5)] ?? 0,
    p95_triangles: trisSorted[Math.floor(trisSorted.length * 0.95)] ?? 0,
    total_glb_megabytes: +(totalGlbBytes / (1024 * 1024)).toFixed(2),
    total_implicit_colliders: totalImplicit,
    total_convex_hull_colliders: totalHulls,
    implicit_shape_breakdown: shapeTotals,
    total_articulated_joints_verified: totalJoints,
    by_corpus: Object.fromEntries(
      Object.entries(byCorpus).map(([k, v]) => [
        k,
        {
          ...v,
          end_to_end_rate_pct: +((100 * v.verified_glb_ok) / Math.max(1, v.attempted_python || v.compiled_cad)).toFixed(2),
        },
      ]),
    ),
    quarantined_csg: quarantinedItems,
    failures: results
      .filter((r) => !r.ok)
      .map((r) => ({ id: r.id, corpus: r.corpus, issues: r.issues })),
    items: results,
  };

  await fs.writeFile(reportPath, JSON.stringify(summary, null, 2), "utf8");
  const { items: _omit, ...headline } = summary;
  console.log(JSON.stringify(headline, null, 2));
  console.log(`Wrote ${verifiedOk} verified .glb files + report to ${outGlbDir}`);
}

if (import.meta.url === pathToFileURL(process.argv[1] || "").href) {
  await main();
}
