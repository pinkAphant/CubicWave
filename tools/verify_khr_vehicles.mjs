#!/usr/bin/env node
// Verify out_sand3d/veh_coupe_group_b.glb and out_sand3d/veh_pickup_4x4.glb
// through @khr3/core loadKhrGlb() + solveWheelLoads().
//
// Run from CubicWave root:
//   node tools/verify_khr_vehicles.mjs

import assert from "node:assert/strict";
import fs from "node:fs";
import { registerHooks } from "node:module";
import path from "node:path";
import { fileURLToPath } from "node:url";

// Headless Node fallback if sibling @pinkaphant/ecctrl symlink in khr3 is mid-rename:
// loadKhrGlb() and solveWheelLoads() do not invoke React components at load/solve time.
registerHooks({
  resolve(specifier, context, nextResolve) {
    try {
      return nextResolve(specifier, context);
    } catch (err) {
      if (specifier.startsWith("@pinkaphant/ecctrl")) {
        return { url: "data:text/javascript,export const TimeControl={};export const EcctrlVehicle={};export const ShapeCastWheel={};export const ThrustPropeller={};export const useCustomGravity=()=>{};", shortCircuit: true };
      }
      throw err;
    }
  },
});

const {
  computeLumpedMassProps,
  ensureHeadlessFileReader,
  loadKhrGlb,
} = await import("/Users/nate/Documents/GitHub/khr3/dist/index.js");
const { solveWheelLoads } = await import("/Users/nate/Documents/GitHub/khr3/dist/vehicle.js");

ensureHeadlessFileReader();

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

const VEHICLES = [
  {
    id: "veh_coupe_group_b",
    file: path.join(ROOT, "out_sand3d", "veh_coupe_group_b.glb"),
    closures: ["hood", "door_fl", "door_fr", "trunk"],
  },
  {
    id: "veh_pickup_4x4",
    file: path.join(ROOT, "out_sand3d", "veh_pickup_4x4.glb"),
    closures: ["hood", "door_fl", "door_fr", "tailgate"],
  },
];

for (const spec of VEHICLES) {
  assert.ok(fs.existsSync(spec.file), `Missing built GLB: ${spec.file}`);
  const bytes = fs.readFileSync(spec.file);
  const bundle = await loadKhrGlb(bytes);

  // 1. 4 detached ShapeCast wheels with Pacejka curves
  assert.equal(bundle.wheels.length, 4, `${spec.id}: expected 4 wheels, got ${bundle.wheels.length}`);
  const wheelNames = bundle.wheels.map((w) => w.nodeName).sort();
  assert.deepEqual(wheelNames, ["wheel_fl", "wheel_fr", "wheel_rl", "wheel_rr"], `${spec.id}: wheel node names`);
  for (const w of bundle.wheels) {
    assert.ok(w.radius > 0.2 && w.radius < 0.6, `${spec.id} ${w.nodeName}: radius=${w.radius}`);
    assert.ok(w.width > 0.15 && w.width < 0.4, `${spec.id} ${w.nodeName}: width=${w.width}`);
    assert.ok(w.lngSlipRatioCurveData?.points?.length >= 4, `${spec.id} ${w.nodeName}: missing lngSlipRatioCurveData`);
    assert.ok(w.latSlipRatioCurveData?.points?.length >= 4, `${spec.id} ${w.nodeName}: missing latSlipRatioCurveData`);
  }

  // 2. Chassis dynamic root + positive mass & inertia
  const chassisBodies = bundle.bodies.filter((b) => !b.isKinematic && b.joint === null);
  assert.ok(chassisBodies.length >= 1, `${spec.id}: expected dynamic root chassis body`);
  const rootBody = chassisBodies.find((b) => b.nodeName === "body") ?? chassisBodies[0];
  assert.ok(rootBody.mass > 500, `${spec.id}: chassis mass=${rootBody.mass}`);
  assert.ok(rootBody.colliders.length >= 5, `${spec.id}: expected split compound chassis colliders, got ${rootBody.colliders.length}`);
  const lumped = computeLumpedMassProps(chassisBodies);
  assert.ok(lumped && lumped.mass > 500, `${spec.id}: lumped chassis mass invalid`);
  const inertia = lumped.inertia ?? lumped.inertiaDiagonal;
  assert.ok(Array.isArray(inertia) && inertia.length === 3, `${spec.id}: missing inertia`);
  for (const k of [0, 1, 2]) {
    assert.ok(inertia[k] > 10, `${spec.id}: inertia[${k}]=${inertia[k]}`);
  }

  // 3. 4 articulated revolute closures anchored to body
  const jointed = bundle.bodies.filter((b) => b.joint !== null);
  const jointNames = jointed.map((b) => b.nodeName).sort();
  assert.deepEqual(jointNames, [...spec.closures].sort(), `${spec.id}: articulated closures mismatch`);
  for (const jb of jointed) {
    assert.equal(jb.joint.kind, "revolute", `${spec.id} ${jb.nodeName}: expected revolute joint`);
    assert.equal(jb.joint.connectedNodeName, "body", `${spec.id} ${jb.nodeName}: expected connected to body`);
    assert.ok(Array.isArray(jb.joint.limits), `${spec.id} ${jb.nodeName}: expected angular limits`);
    assert.ok(jb.mass > 5, `${spec.id} ${jb.nodeName}: expected positive panel mass, got ${jb.mass}`);
  }

  // 4. solveWheelLoads() distribution
  const solved = solveWheelLoads(bundle.wheels, bundle.totalDynamicMass, bundle.centerOfMass);
  assert.equal(solved.length, 4, `${spec.id}: solveWheelLoads count`);
  const cornerSum = solved.reduce((acc, sw) => acc + sw.cornerMassKg, 0);
  assert.ok(Math.abs(cornerSum - bundle.totalDynamicMass) < 1e-3, `${spec.id}: corner mass sum mismatch`);
  for (const sw of solved) {
    assert.ok(sw.cornerMassKg > 50, `${spec.id} ${sw.tag.nodeName}: cornerMassKg=${sw.cornerMassKg}`);
    assert.ok(sw.springK > 1000, `${spec.id} ${sw.tag.nodeName}: springK=${sw.springK}`);
    assert.ok(sw.dampingC > 100, `${spec.id} ${sw.tag.nodeName}: dampingC=${sw.dampingC}`);
  }

  // 5. IK sockets & engine/Pacejka tune
  for (const sock of ["driver_seat", "passenger_seat", "steering_wheel"]) {
    assert.ok(Array.isArray(bundle.sockets[sock]) && bundle.sockets[sock].length === 3, `${spec.id}: missing socket ${sock}`);
  }
  assert.ok(bundle.tune, `${spec.id}: missing scene.extras.tune`);
  assert.ok(bundle.tune.engineHorsepower > 200, `${spec.id}: engineHorsepower=${bundle.tune.engineHorsepower}`);
  assert.ok(Array.isArray(bundle.tune.gearRatios) && bundle.tune.gearRatios.length >= 5, `${spec.id}: gearRatios`);
  assert.ok(bundle.tune.engineTorqueCurveData?.points?.length >= 4, `${spec.id}: engineTorqueCurveData`);
  assert.ok(bundle.tune.steerAngleCurveData?.points?.length >= 3, `${spec.id}: steerAngleCurveData`);

  console.log(
    `PASS ${spec.id}: mass=${bundle.totalDynamicMass.toFixed(1)}kg, ` +
    `colliders=${rootBody.colliders.length}, closures=[${jointNames.join(",")}], ` +
    `wheels=${solved.map((w) => `${w.tag.nodeName}:${w.cornerMassKg.toFixed(0)}kg`).join(" ")}`,
  );
}
