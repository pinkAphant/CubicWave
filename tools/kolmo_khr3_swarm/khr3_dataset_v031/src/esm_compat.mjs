/**
 * @fileoverview `@khr3/cad@0.31.0` superset ESM bridge.
 *
 * Re-exports 100% of `@khr3/cad@0.31.0` (`compileCadDocument`, `analyzeGeometry`, `profileSolid`,
 * `panelSolid`, `panelCells`, `drivenAxis`, `implicitCollider`, `primitiveCollider`, `declarePrimitive`,
 * `hollowBoxSolid`, `revolveSolid`, `sweepSolid`, etc.) alongside the 9 pure Three.js imperative
 * mesh/mass helpers (`boxMassProperties`, `boxPart`, `createCadMaterial`, `finalizeGeometry`,
 * `geometryFromTriangles`, `loftClosedSectionRings`, `makeSocket`, `revolveProfile`, `sweepPipe`)
 * used by the 811 integer-millimeter ESM rows in `data/{train,valid}.jsonl` and `programs/*.mjs`.
 */
import * as THREE from 'three';
import { toCreasedNormals } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import { declarePrimitive } from '@khr3/cad';

export * from '@khr3/cad';

const VERTEX_LATTICE_STEPS_PER_M = 1024;
const _vA = new THREE.Vector3();
const _vB = new THREE.Vector3();
const _vC = new THREE.Vector3();
const _e1 = new THREE.Vector3();
const _e2 = new THREE.Vector3();
const _nrm = new THREE.Vector3();

export function qMm(value) {
  if (!Number.isFinite(value)) return 0;
  const s = Math.round(value * 1000) / 1000;
  return Object.is(s, -0) ? 0 : s;
}

function snapVertexScalar(value) {
  if (!Number.isFinite(value)) return 0;
  const snapped = Math.round(value * VERTEX_LATTICE_STEPS_PER_M) / VERTEX_LATTICE_STEPS_PER_M;
  return Object.is(snapped, -0) ? 0 : snapped;
}

function snapVertexVec3(point) {
  return [snapVertexScalar(point[0]), snapVertexScalar(point[1]), snapVertexScalar(point[2])];
}

function snapGeometryToLattice(geometry) {
  const pos = geometry.getAttribute('position');
  if (!pos) return geometry;
  for (let i = 0; i < pos.count; i += 1) {
    pos.setXYZ(
      i,
      snapVertexScalar(pos.getX(i)),
      snapVertexScalar(pos.getY(i)),
      snapVertexScalar(pos.getZ(i)),
    );
  }
  pos.needsUpdate = true;
  return geometry;
}

function triangleSignedVolume6(a, b, c) {
  return (
    a[0] * (b[1] * c[2] - b[2] * c[1]) +
    a[1] * (b[2] * c[0] - b[0] * c[2]) +
    a[2] * (b[0] * c[1] - b[1] * c[0])
  );
}

function signedVolume6(triangles) {
  let vol = 0;
  for (let i = 0; i < triangles.length; i += 1) {
    const [a, b, c] = triangles[i];
    vol += triangleSignedVolume6(a, b, c);
  }
  return vol;
}

export function applyBoxUVs(geometry, tileMeters = 0.55) {
  const pos = geometry.getAttribute('position');
  if (!pos || pos.count < 3) return geometry;

  const invTile = 1 / Math.max(0.05, tileMeters);
  const uvs = new Float32Array(pos.count * 2);
  const idx = geometry.index;

  const writeVertexUv = (vi, ax, ay, az) => {
    const x = pos.getX(vi);
    const y = pos.getY(vi);
    const z = pos.getZ(vi);
    if (ax >= ay && ax >= az) {
      uvs[vi * 2] = z * invTile;
      uvs[vi * 2 + 1] = y * invTile;
    } else if (ay >= ax && ay >= az) {
      uvs[vi * 2] = x * invTile;
      uvs[vi * 2 + 1] = z * invTile;
    } else {
      uvs[vi * 2] = x * invTile;
      uvs[vi * 2 + 1] = y * invTile;
    }
  };

  const triCount = idx ? Math.floor(idx.count / 3) : Math.floor(pos.count / 3);
  for (let t = 0; t < triCount; t++) {
    const i0 = idx ? idx.getX(t * 3) : t * 3;
    const i1 = idx ? idx.getX(t * 3 + 1) : t * 3 + 1;
    const i2 = idx ? idx.getX(t * 3 + 2) : t * 3 + 2;
    _vA.fromBufferAttribute(pos, i0);
    _vB.fromBufferAttribute(pos, i1);
    _vC.fromBufferAttribute(pos, i2);
    _e1.subVectors(_vB, _vA);
    _e2.subVectors(_vC, _vA);
    _nrm.crossVectors(_e1, _e2);
    const ax = Math.abs(_nrm.x);
    const ay = Math.abs(_nrm.y);
    const az = Math.abs(_nrm.z);
    writeVertexUv(i0, ax, ay, az);
    writeVertexUv(i1, ax, ay, az);
    writeVertexUv(i2, ax, ay, az);
  }

  geometry.setAttribute('uv', new THREE.BufferAttribute(uvs, 2));
  return geometry;
}

export function geometryFromTriangles(triangles, snapToLattice = true) {
  const positions = [];
  const normals = [];
  const ab = new THREE.Vector3();
  const ac = new THREE.Vector3();
  for (const triangle of triangles) {
    const a = snapToLattice ? snapVertexVec3(triangle[0]) : triangle[0];
    const b = snapToLattice ? snapVertexVec3(triangle[1]) : triangle[1];
    const c = snapToLattice ? snapVertexVec3(triangle[2]) : triangle[2];
    ab.set(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
    ac.set(c[0] - a[0], c[1] - a[1], c[2] - a[2]);
    const normal = ab.cross(ac);
    if (normal.lengthSq() < 1e-18) continue;
    normal.normalize();
    positions.push(a[0], a[1], a[2], b[0], b[1], b[2], c[0], c[1], c[2]);
    for (let v = 0; v < 3; v += 1) normals.push(normal.x, normal.y, normal.z);
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  geometry.setAttribute('normal', new THREE.Float32BufferAttribute(normals, 3));
  geometry.computeBoundingBox();
  geometry.computeBoundingSphere();
  return geometry;
}

function pruneDegenerateTriangles(rawGeo) {
  const geo = rawGeo.index ? rawGeo.toNonIndexed() : rawGeo;
  const pos = geo.getAttribute('position');
  if (!pos || pos.count < 3) return geo;
  const triCount = Math.floor(pos.count / 3);
  let keepCount = 0;
  const keep = new Uint8Array(triCount);
  for (let t = 0; t < triCount; t += 1) {
    const i0 = t * 3;
    _vA.fromBufferAttribute(pos, i0);
    _vB.fromBufferAttribute(pos, i0 + 1);
    _vC.fromBufferAttribute(pos, i0 + 2);
    _e1.subVectors(_vB, _vA);
    _e2.subVectors(_vC, _vA);
    if (_nrm.crossVectors(_e1, _e2).lengthSq() > 1e-18) {
      keep[t] = 1;
      keepCount += 1;
    }
  }
  if (keepCount === triCount) return geo;

  const clean = new THREE.BufferGeometry();
  const outVertCount = keepCount * 3;
  for (const [attrName, attr] of Object.entries(geo.attributes)) {
    const itemSize = attr.itemSize;
    const ArrayCtor = attr.array.constructor;
    const outArr = new ArrayCtor(outVertCount * itemSize);
    const srcArr = attr.array;
    let w = 0;
    for (let t = 0; t < triCount; t += 1) {
      if (!keep[t]) continue;
      const srcBase = t * 3 * itemSize;
      const dstBase = w * 3 * itemSize;
      for (let k = 0; k < 3 * itemSize; k += 1) {
        outArr[dstBase + k] = srcArr[srcBase + k];
      }
      w += 1;
    }
    clean.setAttribute(attrName, new THREE.BufferAttribute(outArr, itemSize, attr.normalized));
  }
  if (geo !== rawGeo) geo.dispose();
  return clean;
}

export function finalizeGeometry(rawGeo, opts = {}) {
  const flatShading = opts.flatShading ?? true;
  const snapToLattice = opts.snapToLattice ?? false;
  const creaseDeg = opts.creaseDeg ?? 32;
  const uvTileM = opts.uvTileM ?? 0.55;
  const forceBoxUVs = opts.forceBoxUVs ?? false;

  if (opts.rotate) {
    if (opts.rotate[0]) rawGeo.rotateX(opts.rotate[0]);
    if (opts.rotate[1]) rawGeo.rotateY(opts.rotate[1]);
    if (opts.rotate[2]) rawGeo.rotateZ(opts.rotate[2]);
  }
  if (opts.translate && (opts.translate[0] || opts.translate[1] || opts.translate[2])) {
    rawGeo.translate(opts.translate[0], opts.translate[1], opts.translate[2]);
  }
  if (snapToLattice) {
    snapGeometryToLattice(rawGeo);
  }

  const pruned = pruneDegenerateTriangles(rawGeo);
  if (pruned !== rawGeo) rawGeo.dispose();

  let geo;
  if (flatShading) {
    geo = pruned.index ? pruned.toNonIndexed() : pruned;
    if (geo !== pruned) pruned.dispose();
    if (snapToLattice) snapGeometryToLattice(geo);
    geo.computeVertexNormals();
  } else {
    const creased = toCreasedNormals(pruned, THREE.MathUtils.degToRad(creaseDeg));
    if (creased !== pruned) pruned.dispose();
    geo = snapToLattice ? snapGeometryToLattice(creased) : creased;
  }

  if (forceBoxUVs || !geo.getAttribute('uv')) {
    applyBoxUVs(geo, uvTileM);
  }
  geo.computeBoundingBox();
  geo.computeBoundingSphere();
  return geo;
}

export function buildLoftedSolid(rings, options = {}) {
  if (!Array.isArray(rings) || rings.length < 2) {
    throw new Error('Lofted solid requires at least two cross-section rings');
  }
  const ringLen = rings[0].length;
  if (ringLen < 3 || rings.some((r) => r.length !== ringLen)) {
    throw new Error('All lofted solid rings must share the same vertex count >= 3');
  }

  const capStart = options.capStart !== false;
  const capEnd = options.capEnd !== false;
  const triangles = [];

  const pushValid = (target, a, b, c) => {
    const abx = b[0] - a[0], aby = b[1] - a[1], abz = b[2] - a[2];
    const acx = c[0] - a[0], acy = c[1] - a[1], acz = c[2] - a[2];
    const nx = aby * acz - abz * acy;
    const ny = abz * acx - abx * acz;
    const nz = abx * acy - aby * acx;
    if (nx * nx + ny * ny + nz * nz > 1e-20) {
      target.push([a, b, c]);
    }
  };

  for (let s = 0; s + 1 < rings.length; s += 1) {
    const r0 = rings[s];
    const r1 = rings[s + 1];
    for (let i = 0; i < ringLen; i += 1) {
      const j = (i + 1) % ringLen;
      pushValid(triangles, r0[i], r0[j], r1[j]);
      pushValid(triangles, r0[i], r1[j], r1[i]);
    }
  }

  const buildCapFan = (ring, reverse) => {
    const fan = [];
    let rx = 0, ry = 0, rz = 0;
    for (const p of ring) {
      rx += p[0];
      ry += p[1];
      rz += p[2];
    }
    const center = [rx / ring.length, ry / ring.length, rz / ring.length];
    for (let i = 0; i < ring.length; i += 1) {
      const j = (i + 1) % ring.length;
      if (reverse) pushValid(fan, center, ring[j], ring[i]);
      else pushValid(fan, center, ring[i], ring[j]);
    }
    return fan;
  };

  const startCapTris = buildCapFan(rings[0], true);
  const endCapTris = buildCapFan(rings[rings.length - 1], false);

  let signedVol6 = 0;
  for (const tri of triangles) signedVol6 += triangleSignedVolume6(tri[0], tri[1], tri[2]);
  for (const tri of startCapTris) signedVol6 += triangleSignedVolume6(tri[0], tri[1], tri[2]);
  for (const tri of endCapTris) signedVol6 += triangleSignedVolume6(tri[0], tri[1], tri[2]);

  if (capStart) triangles.push(...startCapTris);
  if (capEnd) triangles.push(...endCapTris);

  if (signedVol6 < 0) {
    for (let i = 0; i < triangles.length; i += 1) {
      const tri = triangles[i];
      triangles[i] = [tri[0], tri[2], tri[1]];
    }
  }

  return finalizeGeometry(geometryFromTriangles(triangles, options.snapToLattice === true), options);
}

export function makeChamferBox(size, bevelM, options = {}) {
  const [w, h, d] = size;
  if (!(w > 0 && h > 0 && d > 0)) throw new Error('ChamferBox dimensions must be positive');
  const minDim = Math.min(w, h, d);
  const minB = Math.min(0.0015, minDim * 0.12);
  const b = THREE.MathUtils.clamp(bevelM ?? options.bevelM ?? minDim * 0.11, minB, minDim * 0.34);
  const hw = w * 0.5;
  const hh = h * 0.5;
  const hd = d * 0.5;

  const octRing = (rx, ry, c, z) => {
    const xIn = Math.max(1e-4, rx - c);
    const yIn = Math.max(1e-4, ry - c);
    return [
      [-xIn, -ry, z],
      [xIn, -ry, z],
      [rx, -yIn, z],
      [rx, yIn, z],
      [xIn, ry, z],
      [-xIn, ry, z],
      [-rx, yIn, z],
      [-rx, -yIn, z],
    ];
  };

  const endRx = Math.max(2e-4, hw - b);
  const endRy = Math.max(2e-4, hh - b);
  const endC = Math.min(b * 0.5, Math.min(endRx, endRy) * 0.45);
  const zIn = Math.max(0, hd - b);

  const rings =
    zIn > 1e-5
      ? [
          octRing(endRx, endRy, endC, -hd),
          octRing(hw, hh, b, -zIn),
          octRing(hw, hh, b, zIn),
          octRing(endRx, endRy, endC, hd),
        ]
      : [octRing(endRx, endRy, endC, -hd), octRing(hw, hh, b, 0), octRing(endRx, endRy, endC, hd)];

  return buildLoftedSolid(rings, options);
}

export function makeLathe(profile, sides = 16, options = {}) {
  if (profile.length < 2 || !Number.isInteger(sides) || sides < 3) {
    throw new Error('Lathe profile and sides are too small');
  }
  const rings = profile.map(([radius, height]) => {
    if (!Number.isFinite(radius) || !(radius >= 0) || !Number.isFinite(height)) {
      throw new Error('Lathe radii must be finite and nonnegative');
    }
    if (radius < 1e-9) return [[0, height, 0]];
    return Array.from({ length: sides }, (_, index) => {
      const angle = (index / sides) * Math.PI * 2;
      return [Math.cos(angle) * radius, height, Math.sin(angle) * radius];
    });
  });

  const triangles = [];
  for (let row = 0; row + 1 < rings.length; row += 1) {
    const lower = rings[row];
    const upper = rings[row + 1];
    if (lower.length === 1 && upper.length === 1) continue;
    for (let index = 0; index < sides; index += 1) {
      const next = (index + 1) % sides;
      if (lower.length === 1) triangles.push([lower[0], upper[index], upper[next]]);
      else if (upper.length === 1) triangles.push([lower[index], upper[0], lower[next]]);
      else {
        triangles.push(
          [lower[index], upper[index], upper[next]],
          [lower[index], upper[next], lower[next]],
        );
      }
    }
  }
  if (signedVolume6(triangles) < 0) {
    for (let i = 0; i < triangles.length; i += 1) {
      const [a, b, c] = triangles[i];
      triangles[i] = [a, c, b];
    }
  }
  return finalizeGeometry(geometryFromTriangles(triangles, options.snapToLattice === true), options);
}

export function makeSweptTube(points, radius, opts = {}) {
  if (points.length < 2 || !(radius > 0)) {
    throw new Error('Swept tube requires >= 2 points and positive radius');
  }
  const radial = Math.max(5, Math.round(opts.radialSegments ?? 8));
  const tubular = Math.max(
    points.length * 3,
    Math.round(opts.tubularSegments ?? Math.max(12, points.length * 5)),
  );
  const closed = opts.closed ?? false;
  const curve = new THREE.CatmullRomCurve3(
    points.map((p) => new THREE.Vector3(p[0], p[1], p[2])),
    closed,
    'centripetal',
  );

  const centers = [];
  const tangents = [];
  for (let i = 0; i <= tubular; i += 1) {
    const t = i / tubular;
    centers.push(curve.getPointAt(t));
    tangents.push(curve.getTangentAt(t).normalize());
  }

  const normals = [];
  const binormals = [];
  const t0 = tangents[0];
  const refAxis = Math.abs(t0.y) < 0.9 ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(1, 0, 0);
  const n0 = new THREE.Vector3().crossVectors(refAxis, t0).normalize();
  normals.push(n0);
  binormals.push(new THREE.Vector3().crossVectors(t0, n0).normalize());

  const rotQ = new THREE.Quaternion();
  for (let i = 1; i <= tubular; i += 1) {
    const prevT = tangents[i - 1];
    const currT = tangents[i];
    const prevN = normals[i - 1];
    rotQ.setFromUnitVectors(prevT, currT);
    const currN = prevN.clone().applyQuaternion(rotQ);
    currN.addScaledVector(currT, -currN.dot(currT)).normalize();
    normals.push(currN);
    binormals.push(new THREE.Vector3().crossVectors(currT, currN).normalize());
  }

  if (closed) {
    const nEnd = normals[tubular];
    const b0 = binormals[0];
    const twistAngle = Math.atan2(nEnd.dot(b0), nEnd.dot(n0));
    if (Math.abs(twistAngle) > 1e-6) {
      const twistQ = new THREE.Quaternion();
      for (let i = 1; i <= tubular; i += 1) {
        twistQ.setFromAxisAngle(tangents[i], -twistAngle * (i / tubular));
        normals[i].applyQuaternion(twistQ).normalize();
        binormals[i].crossVectors(tangents[i], normals[i]).normalize();
      }
    }
  }

  const ringCount = closed ? tubular : tubular + 1;
  const rings = [];
  for (let i = 0; i < ringCount; i += 1) {
    const center = centers[i];
    const n = normals[i];
    const b = binormals[i];
    const ring = [];
    for (let j = 0; j < radial; j += 1) {
      const a = (j / radial) * Math.PI * 2;
      const ca = Math.cos(a) * radius;
      const sa = Math.sin(a) * radius;
      ring.push([
        center.x + n.x * ca + b.x * sa,
        center.y + n.y * ca + b.y * sa,
        center.z + n.z * ca + b.z * sa,
      ]);
    }
    rings.push(ring);
  }

  const triangles = [];
  for (let s = 0; s < tubular; s += 1) {
    const r0 = rings[s];
    const r1 = rings[(s + 1) % ringCount];
    for (let j = 0; j < radial; j += 1) {
      const k = (j + 1) % radial;
      triangles.push([r0[j], r0[k], r1[k]], [r0[j], r1[k], r1[j]]);
    }
  }

  if (!closed) {
    const cStart = centers[0];
    const startPt = [cStart.x, cStart.y, cStart.z];
    const rStart = rings[0];
    const cEnd = centers[tubular];
    const endPt = [cEnd.x, cEnd.y, cEnd.z];
    const rEnd = rings[ringCount - 1];
    for (let j = 0; j < radial; j += 1) {
      const k = (j + 1) % radial;
      triangles.push([startPt, rStart[k], rStart[j]]);
      triangles.push([endPt, rEnd[j], rEnd[k]]);
    }
  }

  if (signedVolume6(triangles) < 0) {
    for (let i = 0; i < triangles.length; i += 1) {
      const [a, b, c] = triangles[i];
      triangles[i] = [a, c, b];
    }
  }

  const cadOpts = opts.cad ?? {};
  return finalizeGeometry(geometryFromTriangles(triangles, cadOpts.snapToLattice === true), cadOpts);
}

export function createCadMaterial(name, color, config = {}) {
  const transparent = config.transparent ?? (config.opacity !== undefined && config.opacity < 1);
  const mat = new THREE.MeshPhysicalMaterial({
    name,
    color,
    roughness: config.roughness ?? 0.54,
    metalness: config.metalness ?? 0.08,
    clearcoat: config.clearcoat ?? 0,
    clearcoatRoughness: config.clearcoatRoughness ?? 0.22,
    sheen: config.sheen ?? 0,
    sheenRoughness: config.sheenRoughness ?? 0.6,
    ...(config.sheenColor !== undefined ? { sheenColor: new THREE.Color(config.sheenColor) } : {}),
    transparent,
    opacity: config.opacity ?? 1,
    depthWrite: !transparent,
    emissive:
      config.emissive !== undefined ? new THREE.Color(config.emissive) : new THREE.Color(0x000000),
    emissiveIntensity: config.emissiveIntensity ?? (config.emissive !== undefined ? 0.8 : 0),
    flatShading: config.flatShading ?? true,
    side: config.side ?? (transparent ? THREE.DoubleSide : THREE.FrontSide),
  });
  if (transparent) {
    mat.polygonOffset = true;
    mat.polygonOffsetFactor = -1;
    mat.polygonOffsetUnits = -1;
  }
  return mat;
}

export function boxMassProperties(size, density) {
  if (!Array.isArray(size) || size.length !== 3 || ![...size, density].every((n) => Number.isFinite(n) && n > 0)) {
    throw new RangeError('Dimensions and density must be finite and positive');
  }
  const [x, y, z] = size;
  const mass = x * y * z * density;
  const moment = (a, b) => (mass * (a * a + b * b)) / 12;
  const inertiaDiagonal = [moment(y, z), moment(x, z), moment(x, y)];
  return { mass, inertiaDiagonal };
}

export function boxPart(name, size, pos, material, flatShading = true) {
  const minDim = Math.min(size[0], size[1], size[2]);
  const bevel = Math.min(0.004, Math.max(0.0005, minDim * 0.08));
  const geo = makeChamferBox(size, bevel, {
    snapToLattice: false,
    flatShading,
    forceBoxUVs: true,
    uvTileM: 0.55,
  });
  declarePrimitive(geo, { type: 'box', size: [size[0], size[1], size[2]] });
  const mesh = new THREE.Mesh(geo, material);
  mesh.name = name;
  mesh.position.set(pos[0], pos[1], pos[2]);
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  return mesh;
}

export function makeSocket(name, pos) {
  const o = new THREE.Object3D();
  o.name = name;
  o.position.set(pos[0], pos[1], pos[2]);
  return o;
}

export function sweepPipe(name, points, radius, material, opts = {}) {
  const geo = makeSweptTube(points, radius, {
    tubularSegments: opts.tubularSegments ?? 12,
    radialSegments: Math.max(5, opts.radialSegments ?? 8),
    closed: false,
    cad: {
      snapToLattice: false,
      flatShading: opts.flatShading ?? true,
      forceBoxUVs: true,
      uvTileM: 0.55,
    },
  });
  if (points.length === 2) {
    const axis = new THREE.Vector3(...points[1]).sub(new THREE.Vector3(...points[0]));
    const height = axis.length();
    if (height > 0) {
      declarePrimitive(
        geo,
        { type: 'cylinder', radiusTop: radius, radiusBottom: radius, height },
        new THREE.Vector3(...points[0]).addScaledVector(axis, 0.5).toArray(),
        new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), axis.clone().normalize()).toArray(),
      );
    }
  }
  const mesh = new THREE.Mesh(geo, material);
  mesh.name = name;
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  return mesh;
}

const DEFAULT_MESH_CAD_OPTS = {
  snapToLattice: false,
  flatShading: true,
  uvTileM: 1 / 0.65,
  forceBoxUVs: true,
};

function wrapCadMesh(name, geo, mat, opts = {}) {
  const mesh = new THREE.Mesh(geo, mat);
  mesh.name = name;
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  if (opts.pos) {
    mesh.position.set(qMm(opts.pos[0]), qMm(opts.pos[1]), qMm(opts.pos[2]));
  }
  if (opts.rot) {
    mesh.rotation.set(opts.rot[0], opts.rot[1], opts.rot[2]);
  }
  return mesh;
}

export function loftClosedSectionRings(name, ringsInput, mat, opts = {}) {
  const rings = ringsInput.map((r) => r.map((p) => [qMm(p[0]), qMm(p[1]), qMm(p[2])]));
  const geo = buildLoftedSolid(rings, {
    ...DEFAULT_MESH_CAD_OPTS,
    capStart: opts.capStart,
    capEnd: opts.capEnd,
  });
  return wrapCadMesh(name, geo, mat, opts);
}

export function revolveProfile(name, profileRY, segments, mat, opts = {}) {
  const closedProfile = profileRY.map(([r, y]) => [Math.max(0, qMm(r)), qMm(y)]);
  if (closedProfile.length >= 3) {
    const first = closedProfile[0];
    const last = closedProfile[closedProfile.length - 1];
    const isAnnular = first[0] > 1e-4 && last[0] > 1e-4;
    const isClosed = Math.hypot(first[0] - last[0], first[1] - last[1]) < 1e-4;
    if (isAnnular && !isClosed) {
      closedProfile.push([first[0], first[1]]);
    }
  }
  const rotate =
    opts.rotateX || opts.rotateZ ? [opts.rotateX ?? 0, 0, opts.rotateZ ?? 0] : undefined;
  const geo = makeLathe(closedProfile, Math.max(6, Math.round(segments)), {
    ...DEFAULT_MESH_CAD_OPTS,
    ...(rotate ? { rotate } : {}),
  });
  return wrapCadMesh(name, geo, mat, opts);
}
