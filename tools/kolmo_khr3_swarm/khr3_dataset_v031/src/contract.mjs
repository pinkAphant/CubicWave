/**
 * @fileoverview Concise, bot-friendly `@khr3/cad@0.31.0` integer-millimeter ESM & `kolmo/v1` target contract.
 *
 * Designed so a 0.5B-4B parameter language model can author watertight, zero-Z-fight,
 * physics-ready Khronos `KHR_physics_rigid_bodies` + `KHR_implicit_shapes` assets in one shot.
 */
import * as THREE from 'three';
import {
  analyzeGeometry,
  boxMassProperties,
  boxPart,
  compileCadDocument,
  createCadMaterial,
  declarePrimitive,
  drivenAxis,
  evalCadExpr,
  finalizeGeometry,
  geometryFromTriangles,
  hollowBoxSolid,
  implicitCollider,
  loftClosedSectionRings,
  makeSocket,
  panelCells,
  panelSolid,
  primitiveCollider,
  profileSolid,
  resolveCadParams,
  revolveProfile,
  revolveSolid,
  sweepPipe,
  sweepSolid,
} from './esm_compat.mjs';
import {
  compileKolmoRecipe,
  lowerKolmoRecipe,
  parseKolmoRecipe,
  parseKolmoYaml,
  serializeKolmoYaml,
} from './kolmo_v1.mjs';

export {
  THREE,
  analyzeGeometry,
  boxMassProperties,
  boxPart,
  compileCadDocument,
  compileKolmoRecipe,
  createCadMaterial,
  declarePrimitive,
  drivenAxis,
  evalCadExpr,
  finalizeGeometry,
  geometryFromTriangles,
  hollowBoxSolid,
  implicitCollider,
  loftClosedSectionRings,
  lowerKolmoRecipe,
  makeSocket,
  panelCells,
  panelSolid,
  parseKolmoRecipe,
  parseKolmoYaml,
  primitiveCollider,
  profileSolid,
  resolveCadParams,
  revolveProfile,
  revolveSolid,
  serializeKolmoYaml,
  sweepPipe,
  sweepSolid,
};

/**
 * Converts an exact integer millimeter (`mm`) recipe value into SI meters (`m`)
 * at the `@khr3/cad` primitive boundary.
 *
 * @param {number} n - Dimension or coordinate in millimeters.
 * @returns {number} Value in SI meters (`n * 0.001`).
 */
export const mm = (n) => n * 0.001;

/**
 * Shared hidden material for `khrColliderOnly` convex decomposition cell nodes
 * so `GLTFExporter` serializes the node while `@khr3/core` hides it at render time.
 */
const COLLIDER_CELL_MAT = new THREE.MeshBasicMaterial({
  name: 'Mat_KhrColliderOnly',
  visible: false,
});

/**
 * Creates a GLB-fast, headless-safe `@khr3/cad` material.
 *
 * @param {string} name - Clean material identifier (e.g. `'OakWood'`, `'BrushedSteel'`).
 * @param {string | number} color - Hex color string (`'#a57848'`) or integer (`0xa57848`).
 * @param {Record<string, unknown>} [config] - PBR overrides (`roughness`, `metalness`, `emissive`, etc.).
 * @returns {THREE.MeshPhysicalMaterial}
 */
export function cadMat(name, color, config = {}) {
  return createCadMaterial(name, color, { noCadShader: true, ...config });
}

/**
 * Attaches an open-bore / concave `profileSolid` (`annulus`, `arch`, `door`, or `perforated`)
 * to `parent` and pushes exact, zero-trimesh compound `convexHull` (or `cylinder`) collider specs
 * onto `bodies` so the hole/opening remains physically open in Rapier / `KHR_physics_rigid_bodies`.
 */
export function mountProfileSolid(parent, bodies, spec, material, opts = {}) {
  const solid = profileSolid(spec);
  const geo = finalizeGeometry(solid.geometry, {
    snapToLattice: false,
    flatShading: true,
    forceBoxUVs: true,
    uvTileM: 0.55,
  });
  const mesh = new THREE.Mesh(geo, material);
  mesh.name = spec.name;
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  if (opts.pos) mesh.position.set(opts.pos[0], opts.pos[1], opts.pos[2]);
  if (opts.rot) mesh.rotation.set(opts.rot[0], opts.rot[1], opts.rot[2]);
  parent.add(mesh);

  const friction = opts.friction ?? 0.65;
  solid.colliders.forEach((rawCol, idx) => {
    const promoted = implicitCollider(rawCol);
    if (promoted.shape.type !== 'convexHull' && promoted.shape.type !== 'trimesh') {
      const colNode = new THREE.Object3D();
      colNode.name = `${spec.name}_Col_${idx}`;
      colNode.position.set(...promoted.localPosition);
      colNode.quaternion.set(...promoted.localQuaternion);
      mesh.add(colNode);
      bodies.push({
        nodeName: colNode.name,
        collider: { shape: promoted.shape, friction },
      });
      return;
    }
    if (rawCol.shape.type === 'convexHull') {
      const verts = rawCol.shape.vertices;
      const nVerts = Math.floor(verts.length / 3);
      const indices = [];
      for (let k = 1; k + 1 < nVerts; k++) indices.push(0, k, k + 1);
      const cellGeo = new THREE.BufferGeometry();
      cellGeo.setAttribute('position', new THREE.BufferAttribute(verts, 3));
      cellGeo.setIndex(indices);
      const cellMesh = new THREE.Mesh(cellGeo, COLLIDER_CELL_MAT);
      cellMesh.name = rawCol.shape.meshNodeName || `${spec.name}_Cell_${idx}`;
      cellMesh.userData.khrColliderOnly = true;
      mesh.add(cellMesh);
      bodies.push({
        nodeName: cellMesh.name,
        collider: { meshNodeName: cellMesh.name, convexHull: true, friction },
        extras: { khrColliderOnly: true },
      });
    }
  });

  return { mesh, solid };
}

/**
 * Attaches an extruded shared-seam `panelSolid` (`ControlSurface` face partition) to `parent`
 * and emits convex hull cell colliders via `panelCells`.
 */
export function mountPanelSolid(parent, bodies, spec) {
  const solid = panelSolid(spec.hull, spec.tag, spec.thicknessM);
  if (!solid) throw new RangeError(`mountPanelSolid: empty face partition for tag "${spec.tag}"`);
  const tris = solid.triangles.map(([a, b, c]) => [
    solid.positions[a],
    solid.positions[b],
    solid.positions[c],
  ]);
  const geo = finalizeGeometry(geometryFromTriangles(tris, false), {
    snapToLattice: false,
    flatShading: true,
    forceBoxUVs: true,
    uvTileM: 0.55,
  });
  const mesh = new THREE.Mesh(geo, spec.material);
  mesh.name = spec.name;
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  if (spec.pos) mesh.position.set(spec.pos[0], spec.pos[1], spec.pos[2]);
  parent.add(mesh);

  const cells = panelCells(
    solid,
    [0, 0, 0],
    spec.groupFace ?? (() => `${spec.name}_Cell_0`),
  );
  const friction = spec.friction ?? 0.6;
  cells.forEach((cell, idx) => {
    const promoted = implicitCollider({
      shape: { type: 'convexHull', vertices: cell.vertices, meshNodeName: cell.name },
      localPosition: [0, 0, 0],
      localQuaternion: [0, 0, 0, 1],
    });
    if (promoted.shape.type !== 'convexHull' && promoted.shape.type !== 'trimesh') {
      const colNode = new THREE.Object3D();
      colNode.name = `${spec.name}_Col_${idx}`;
      colNode.position.set(...promoted.localPosition);
      colNode.quaternion.set(...promoted.localQuaternion);
      mesh.add(colNode);
      bodies.push({
        nodeName: colNode.name,
        collider: { shape: promoted.shape, friction },
      });
      return;
    }
    const nVerts = Math.floor(cell.vertices.length / 3);
    const indices = [];
    for (let k = 1; k + 1 < nVerts; k++) indices.push(0, k, k + 1);
    const cellGeo = new THREE.BufferGeometry();
    cellGeo.setAttribute('position', new THREE.BufferAttribute(cell.vertices, 3));
    cellGeo.setIndex(indices);
    const cellMesh = new THREE.Mesh(cellGeo, COLLIDER_CELL_MAT);
    cellMesh.name = `${spec.name}_${cell.name}_${idx}`;
    cellMesh.userData.khrColliderOnly = true;
    mesh.add(cellMesh);
    bodies.push({
      nodeName: cellMesh.name,
      collider: { meshNodeName: cellMesh.name, convexHull: true, friction },
      extras: { khrColliderOnly: true },
    });
  });

  return { mesh, solid };
}

/**
 * Canonical return shape validation contract metadata.
 */
export const CONTRACT_RULES = Object.freeze({
  exportFn: 'build',
  groundMinYToleranceMm: 1.5,
  unitScaleTolerance: 1e-6,
  forbidTrimeshColliders: true,
  requireSingleConnectedIsland: true,
  coplanarZFightStepMinMm: 4,
});
