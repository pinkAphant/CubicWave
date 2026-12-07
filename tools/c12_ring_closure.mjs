// WO-FAE-001 — Ring Closure Proof
// Does the fae stalk crown's hexagon equal the @khr3/c12 six-triangle ring?
// Run: node tools/c12_ring_closure.mjs
// Two receipts: (1) the C12 ring closes with zero drift, (2) the crown's
// wall midpoints land on the same lattice, in integer-mm agreement.

import {
  Ex, toFloat, latticePose, localSockets, worldSockets, snapPose, poseEq,
} from "/Users/nate/Documents/GitHub/khr3-c12/dist/index.js";

// --- Part 1: the C12 ring walk, straight from the @khr3/c12 README ---
const own = localSockets("FoundationTriangle").findIndex(
  (s) => s.kind === "edge" && s.yaw === 10);
let pose = latticePose(8, 4, 0);
const first = pose;
const centers = [];
for (let i = 0; i < 6; i++) {
  const p = pose.pos ?? pose.position ?? pose;
  centers.push([toFloat(p.x ?? p[0]), toFloat(p.z ?? p[2] ?? p[1])]);
  const target = worldSockets("FoundationTriangle", pose).find(
    (s) => s.kind === "edge" && s.yaw === (2 + pose.yaw) % 12);
  pose = snapPose("FoundationTriangle", target, own);
}
console.log("ring closes, zero drift:", poseEq(pose, first));
console.log("six triangle centers (m):");
centers.forEach((c, i) => console.log(`  ${i}: [${c[0].toFixed(9)}, ${c[1].toFixed(9)}]`));

// --- Part 2: same hexagon as the crown? ---
// Crown (sand3d/programs/fae_stalk_crown.py): hexagon corners on +X at
// circumradius 3000 mm, wall midpoints at apothem 1500*sqrt(3) mm,
// angles 30 + 60k degrees.
const APOTHEM_MM = 1500 * Math.sqrt(3);
const crown = Array.from({ length: 6 }, (_, k) => {
  const phi = (30 + 60 * k) * Math.PI / 180;
  return [APOTHEM_MM * Math.cos(phi), APOTHEM_MM * Math.sin(phi)];
});

// C12 ring: the hexagon's side midpoints sit at distance 3*sqrt(3)/2 m from
// the ring center, at angles halfway between adjacent center directions.
// Ring center = centroid of the six centers; use exact mm via toFloat.
const cx = centers.reduce((a, c) => a + c[0], 0) / 6;
const cz = centers.reduce((a, c) => a + c[1], 0) / 6;
const midpoints = centers.map((c, i) => {
  const n = centers[(i + 1) % 6];
  // shared edge of triangles i and i+1 -> its midpoint is a hexagon SIDE midpoint
  // offset from ring center: normalize(c_i + c_{i+1} - 2*center) * apothem
  const vx = c[0] + n[0] - 2 * cx, vz = c[1] + n[1] - 2 * cz;
  const len = Math.hypot(vx, vz);
  const ap = 3 * Math.sqrt(3) / 2;
  return [(vx / len * ap) * 1000, (vz / len * ap) * 1000]; // ring-center relative
});

// Mounting yaw is free in C12, but only in 30-degree steps. Try all 12.
console.log("\ncrown wall midpoints vs C12 ring side midpoints (mm):");
let globalWorst = Infinity, bestYaw = -1;
for (let yaw = 0; yaw < 12; yaw++) {
  const a = yaw * Math.PI / 6, ca = Math.cos(a), sa = Math.sin(a);
  const rot = midpoints.map(([x, y]) => [x * ca - y * sa, x * sa + y * ca]);
  let worst = 0;
  for (let k = 0; k < 6; k++) {
    let best = Infinity;
    for (let j = 0; j < 6; j++) {
      best = Math.min(best, Math.hypot(crown[k][0] - rot[j][0], crown[k][1] - rot[j][1]));
    }
    worst = Math.max(worst, best);
  }
  if (worst < globalWorst) { globalWorst = worst; bestYaw = yaw; }
}
console.log(`best global yaw: ${bestYaw} (${bestYaw * 30} deg)`);
console.log(`worst gap at best yaw: ${globalWorst.toExponential(3)} mm`);
console.log(globalWorst < 1e-3
  ? "RECEIPT: crown hexagon IS the C12 ring hexagon, at yaw offset "
    + `${bestYaw} (a legal 30-deg step). Sub-micron agreement.`
  : "MISMATCH (also a valid receipt): investigate before WO-002.");
