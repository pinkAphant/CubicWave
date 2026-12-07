# WO-C12-019 / WO-C12-025 / WO-C12-026 live integration receipt

Date: 2026-11-30

## Scope

Standalone live integration in `threejs-khr-world` using the completed CubicWave GLBs and the existing, unmodified elevator, escalator, and drawbridge controllers. The integration proves real KHR loading and disposal, real Rapier joints and mechanism motion, physical player/luggage support, and physical/HUD command wiring.

No existing controller, shared package configuration, source asset, or unrelated scene was edited.

## Verified results

### Browser / Ecctrl evidence

Command:

```bash
cd /Users/nate/Documents/GitHub/threejs-khr-world
npx playwright test --config src/integration/urbanMechanisms/playwright.config.ts
```

Result: **4 passed, 0 failed** in 2.6 minutes.

1. Standalone scene loaded all seven GLB instances, initialized live controllers and bodies, and reported exactly 75 kg for the Ecctrl player and 25 kg for each luggage body, with no page errors.
2. Real Ecctrl and 25 kg elevator luggage rose approximately 6 m to floor two and settled, with no page errors.
3. Real Ecctrl and 25 kg escalator luggage completed supported up and down rides, with no page errors. Software rendering advanced about 13 physics steps per wall-clock second in the diagnostic run; each 60-second wait was therefore marginal and the final per-ride condition wait is 90 seconds without changing any position or support tolerance.
4. The mesh command path opened the real drawbridge joints while traffic remained blocked and the deck remained non-traversable, with no page errors.

The browser drawbridge check proves the opening command path and interlocks. The complete open/locked-close/stalled-leaf cycle is proved in the headless real-Rapier test below, not claimed as a full browser close-cycle test.

### Headless real-GLB / real-Rapier evidence

Command:

```bash
node --import tsx --test tests/urbanMechanismsIntegration.test.ts
```

Result: **7 passed, 0 failed**.

Coverage includes:

- 24 real GLB loads with complete double-dispose coverage.
- Three assembly lifecycles returning 16 bodies, 44 colliders, and 15 joints to zero.
- Elevator player/luggage round trips with measured door interlocks.
- Complete escalator up/down rides for both rider types.
- A full fail-closed drawbridge open, locked close, and stalled-leaf cycle under normal 9.81 m/s² gravity.
- Physical control-name routing.

### Focused controller regression tests

Command:

```bash
node --import tsx --test src/core/elevatorController.test.ts src/core/escalatorController.test.ts tests/drawbridgeController.test.ts
```

Result: **16 passed, 0 failed**.

### Static checks and build

Commands:

```bash
npm run lint
npx vite build --config src/integration/urbanMechanisms/vite.config.ts
```

Results: TypeScript passed; the isolated Vite production build passed. Vite emitted only its non-fatal large-chunk warning for the approximately 3.6 MB JavaScript bundle.

## Integration adaptations

- `prepareUrbanMechanismBundle` re-parents exported jointed siblings with world-transform-preserving `Object3D.attach` and restores named cab buttons merged by export.
- Elevator assembly colliders use group `0x0004fffb` to prevent sibling enclosure/door jams while retaining rider/world collision.
- Joint damping uses `3 * sqrt(stiffness * effectiveInertia)`, a damping ratio of 1.5. Earlier measurements showed ratio 2 took about 363 seconds to open the drawbridge, ratio 1.5 took about 221 seconds in the original zero-gravity setup, and ratio 1.25 crossed the closed stop.
- The elevator receives a 12,988.4404 N cab-tree counterweight through `applyElevatorCounterweight`; world gravity is applied once, not duplicated through assembly custom gravity.
- Revolute position-drive stiffness is at least `mass * 9.81 * gravityLeverArm / 0.005`, preserving any stronger authored value. The exported 180 N·m/rad placeholder could not lift the 24,000 kg leaf or 48 kg barrier under normal gravity. The first travel-only sizing attempt still stalled at 1.154 rad against a 1.309 rad target; sizing for worst-case static sag below 0.005 rad passed both the complete headless cycle and the browser opening proof.
- Ecctrl uses a real 75 kg capsule and each luggage capsule has a real 25 kg mass.
- Escalator riders use `EscalatorRiderAdapter` to convert supported-path displacement into physical velocity. Rapier retains gravity, contacts, and final transforms; riders are not transform-animated during rides.
- Browser assets are loaded directly from `CubicWave/out_sand3d`. The integration-only Vite configuration permits that directory and builds `urban-mechanisms.html` without changing the shared Vite configuration.
- HUD and mesh clicks share `resolveUrbanMechanismControl`; all 24 escalator tread visuals are wired.

## Playable scene

```bash
cd /Users/nate/Documents/GitHub/threejs-khr-world
npm run dev -- --config src/integration/urbanMechanisms/vite.config.ts
```

Open `urban-mechanisms.html` on the reported Vite server. The isolated configuration is required because the default development server does not permit the external CubicWave GLB paths.

## New files

### `threejs-khr-world`

- `urban-mechanisms.html`
- `src/integration/urbanMechanisms/main.tsx`
- `src/integration/urbanMechanisms/UrbanMechanismsScene.tsx`
- `src/integration/urbanMechanisms/runtime.ts`
- `src/integration/urbanMechanisms/styles.css`
- `src/integration/urbanMechanisms/vite.config.ts`
- `src/integration/urbanMechanisms/playwright.config.ts`
- `tests/urbanMechanisms.browser.spec.ts`
- `tests/urbanMechanismsIntegration.test.ts`

### `CubicWave`

- `delivery/urban-mechanisms-integration/REPORT.md`

## Remaining out-of-scope project-suite failures

Command:

```bash
npm test
```

Result: **117 passed, 4 failed out of 121**. The failures are the generic `tests/urbanArticulatedAssets.test.ts` subtests for `c12_drawbridge_leaf_3x6`, `c12_elevator_3x3`, `c12_elevator_6x6`, and their aggregate parent test. That sweep uses `src/integration/urbanArticulated/audit`, not this receipt's `urbanMechanisms` adapter. Its reported failures concern generic open/closed target holding and limit violations. No unrelated audit or controller files were changed to mask them.

No Vite, Playwright, or Node development server for this integration remained running after verification.
