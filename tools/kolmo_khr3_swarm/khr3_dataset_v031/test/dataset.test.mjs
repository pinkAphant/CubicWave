import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs/promises';
import path from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import {
  THREE,
  boxMassProperties,
  boxPart,
  cadMat,
  drivenAxis,
  mm,
  mountPanelSolid,
  mountProfileSolid,
} from '../src/contract.mjs';
import { verifyCadAsset, verifyCadCodeString, verifyCadFile } from '../src/verify.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT_DIR = path.resolve(__dirname, '..');

test('1. contract + verifier accept clean integer-mm asset with open-bore profileSolid, panelSolid, and drivenAxis joint in <5 ms', async () => {
  const oak = cadMat('Oak', '#a57848');
  const steel = cadMat('Steel', '#707880', { metalness: 0.85, roughness: 0.28 });
  function buildFixture() {
    const scene = new THREE.Group();
    scene.name = 'VerifierFixture';
    const bodies = [];

    const base = new THREE.Group();
    base.name = 'Base';
    base.add(boxPart('Plinth', [mm(800), mm(80), mm(440)], [0, mm(40), 0], oak));
    base.add(boxPart('PostL', [mm(60), mm(620), mm(400)], [mm(-370), mm(390), 0], oak));
    base.add(boxPart('PostR', [mm(60), mm(620), mm(400)], [mm(370), mm(390), 0], oak));
    base.add(boxPart('TopDeck', [mm(820), mm(40), mm(460)], [0, mm(720), 0], oak));
    bodies.push(
      { nodeName: 'Base', motion: { isKinematic: true } },
      { nodeName: 'Plinth', collider: { shape: { type: 'box', size: [mm(800), mm(80), mm(440)] }, friction: 0.7 } },
      { nodeName: 'PostL', collider: { shape: { type: 'box', size: [mm(60), mm(620), mm(400)] }, friction: 0.7 } },
      { nodeName: 'PostR', collider: { shape: { type: 'box', size: [mm(60), mm(620), mm(400)] }, friction: 0.7 } },
      { nodeName: 'TopDeck', collider: { shape: { type: 'box', size: [mm(820), mm(40), mm(460)] }, friction: 0.7 } },
    );

    mountProfileSolid(
      base,
      bodies,
      {
        name: 'OpenArchHeader',
        depthM: mm(120),
        densityKgM3: 1800,
        profile: { kind: 'arch', diameterM: mm(740), boreM: mm(520), segments: 8 },
      },
      steel,
      { pos: [0, mm(740), 0] },
    );

    const hull = {
      positions: [
        [mm(-340), mm(80), mm(-190)],
        [mm(340), mm(80), mm(-190)],
        [mm(340), mm(700), mm(-190)],
        [mm(-340), mm(700), mm(-190)],
      ],
      offsets: [
        [0, 0, -1],
        [0, 0, -1],
        [0, 0, -1],
        [0, 0, -1],
      ],
      triangles: [
        [0, 1, 2],
        [0, 2, 3],
      ],
      faceTags: ['back', 'back'],
    };
    mountPanelSolid(base, bodies, {
      name: 'BackPanel',
      hull,
      tag: 'back',
      thicknessM: mm(20),
      material: oak,
    });
    scene.add(base);

    const door = new THREE.Group();
    door.name = 'DoorLeaf';
    door.position.set(mm(-340), mm(80), mm(212));
    door.add(boxPart('DoorSlab', [mm(336), mm(616), mm(24)], [mm(168), mm(308), 0], oak));
    scene.add(door);

    bodies.push(
      {
        nodeName: 'DoorLeaf',
        motion: boxMassProperties([mm(336), mm(616), mm(24)], 650),
        joint: {
          connectedNodeName: 'Base',
          ...drivenAxis({ kind: 'revolute', axis: [0, -1, 0], limits: [0, 1.6], stiffness: 42, damping: 6 }),
        },
      },
      { nodeName: 'DoorSlab', collider: { shape: { type: 'box', size: [mm(336), mm(616), mm(24)] }, friction: 0.5 } },
    );

    return { scene, bodies };
  }

  // JIT warm V8 + GLTFExporter/GLTFLoader
  for (let i = 0; i < 18; i++) await verifyCadAsset(buildFixture);

  const runs = 30;
  const t0 = performance.now();
  let last;
  for (let i = 0; i < runs; i++) {
    last = await verifyCadAsset(buildFixture, {
      expectedBoundsMm: [820, 1110, 460],
      requiredJoints: ['DoorLeaf'],
    });
  }
  const avgMs = (performance.now() - t0) / runs;

  assert.equal(last.ok, true, `Issues: ${last.issues.join('; ')}`);
  assert.equal(last.reward, 1.0);
  assert.equal(last.joints, 1);
  assert.equal(last.islandCount, 1);
  assert.ok(avgMs < 5.0, `Expected <5 ms warm verification, got ${avgMs.toFixed(3)} ms`);
});

test('2. verifier rejects grounding error, non-unit scale, floating islands, coplanar Z-fights, and trimesh colliders', async () => {
  const mat = cadMat('TestMat', '#8899aa');

  // (a) Grounding + floating islands + non-unit scale
  const bad1 = () => {
    const scene = new THREE.Group();
    const base = new THREE.Group();
    base.name = 'Base';
    const b1 = boxPart('BoxA', [mm(200), mm(200), mm(200)], [0, mm(150), 0], mat); // minY = 50 mm!
    b1.scale.set(1.2, 1, 1);
    const b2 = boxPart('BoxFloating', [mm(100), mm(100), mm(100)], [0, mm(600), 0], mat);
    base.add(b1, b2);
    scene.add(base);
    return {
      scene,
      bodies: [
        { nodeName: 'Base', motion: { isKinematic: true } },
        { nodeName: 'BoxA', collider: { meshNodeName: 'BoxA', convexHull: false } },
      ],
    };
  };

  const r1 = await verifyCadAsset(bad1);
  assert.equal(r1.ok, false);
  assert.ok(r1.reward < 0.5);
  assert.ok(r1.issues.some((s) => s.startsWith('grounding_error')));
  assert.ok(r1.issues.some((s) => s.startsWith('non_unit_scale')));
  assert.ok(r1.issues.some((s) => s.startsWith('floating_islands')));
  assert.ok(r1.issues.some((s) => s.startsWith('trimesh_collider_forbidden')));

  // (b) Coplanar Z-fight between two overlapping same-plane boxes
  const badZFight = () => {
    const scene = new THREE.Group();
    const base = new THREE.Group();
    base.name = 'Base';
    base.add(boxPart('SlabA', [mm(400), mm(100), mm(400)], [0, mm(50), 0], mat));
    base.add(boxPart('SlabB', [mm(240), mm(100), mm(240)], [0, mm(50), 0], mat)); // coplanar top & bottom!
    scene.add(base);
    return {
      scene,
      bodies: [
        { nodeName: 'Base', motion: { isKinematic: true } },
        { nodeName: 'SlabA', collider: { shape: { type: 'box', size: [mm(400), mm(100), mm(400)] } } },
      ],
    };
  };
  const r2 = await verifyCadAsset(badZFight);
  assert.equal(r2.ok, false);
  assert.ok(r2.issues.some((s) => s.startsWith('coplanar_z_fight')));
});

test('3. all 40+ gold reference programs in programs/*.mjs verify at 100% pass rate (reward === 1.0)', async () => {
  const progDir = path.join(ROOT_DIR, 'programs');
  const files = (await fs.readdir(progDir)).filter((f) => f.endsWith('.mjs')).sort();
  assert.ok(files.length >= 40, `Expected >= 40 gold programs, found ${files.length}`);

  let articulatedCount = 0;
  for (const file of files) {
    const res = await verifyCadFile(path.join(progDir, file));
    assert.equal(res.ok, true, `${file} failed: ${res.issues.join('; ')}`);
    assert.equal(res.reward, 1.0, `${file} reward ${res.reward}`);
    if (res.joints > 0) articulatedCount += 1;
  }
  assert.ok(articulatedCount >= 18, `Expected >= 18 articulated gold programs, found ${articulatedCount}`);
});

test('4. SFT dataset gate: data/train.jsonl + data/valid.jsonl exceed 500+ rows and pass 100% verification', async () => {
  const trainRaw = await fs.readFile(path.join(ROOT_DIR, 'data', 'train.jsonl'), 'utf8');
  const validRaw = await fs.readFile(path.join(ROOT_DIR, 'data', 'valid.jsonl'), 'utf8');
  const trainLines = trainRaw.trim().split('\n').filter(Boolean);
  const validLines = validRaw.trim().split('\n').filter(Boolean);
  const totalRows = trainLines.length + validLines.length;

  assert.ok(totalRows >= 500, `Expected >= 500 verified SFT rows, found ${totalRows}`);
  assert.ok(validLines.length >= 50, `Expected >= 50 validation rows, found ${validLines.length}`);

  // Verify every single row in both splits end-to-end
  const seenIds = new Set();
  for (const [splitName, lines] of [['train', trainLines], ['valid', validLines]]) {
    for (let i = 0; i < lines.length; i++) {
      const row = JSON.parse(lines[i]);
      assert.ok(!seenIds.has(row.id), `Duplicate row ID across splits: ${row.id}`);
      seenIds.add(row.id);
      assert.equal(row.messages.length, 3, `${splitName}#${i} must have 3 ChatML messages`);

      const rep = await verifyCadCodeString(row.messages[2].content, {
        expectedBoundsMm: row.boundsMm,
      });
      assert.equal(rep.ok, true, `${splitName}#${i} (${row.id}) failed: ${rep.issues.join('; ')}`);
      assert.ok(rep.reward >= 0.95, `${splitName}#${i} (${row.id}) reward ${rep.reward} < 0.95`);
    }
  }
});

test('5. CLI stdin batch RLVR scorer (used by kaggle_qlora_khr3_cad.py GRPO) scores batch JSONL cleanly', async () => {
  const validRaw = await fs.readFile(path.join(ROOT_DIR, 'data', 'valid.jsonl'), 'utf8');
  const sampleRows = validRaw
    .trim()
    .split('\n')
    .slice(0, 5)
    .map((l) => JSON.parse(l));

  const stdinPayload = sampleRows
    .map((r) => JSON.stringify({ code: r.messages[2].content, options: { expectedBoundsMm: r.boundsMm } }))
    .join('\n');

  const proc = spawnSync(process.execPath, [path.join(ROOT_DIR, 'src', 'verify.mjs'), '--stdin'], {
    cwd: ROOT_DIR,
    input: stdinPayload,
    encoding: 'utf8',
  });
  assert.equal(proc.status, 0, proc.stderr);
  const reports = proc.stdout
    .trim()
    .split('\n')
    .map((l) => JSON.parse(l));
  assert.equal(reports.length, 5);
  for (const rep of reports) {
    assert.equal(rep.ok, true);
    assert.equal(rep.reward, 1.0);
  }
});

test('6. unified kolmo/v1 (@khr3/cad@0.31.0 KhrCadDocument JSON + YAML) corpus exceeds 3,500+ rows with 0 baseAssetId leakage and 0 trimesh colliders', async () => {
  const manifest = JSON.parse(
    await fs.readFile(path.join(ROOT_DIR, 'data_kolmo_v1', 'manifest.json'), 'utf8'),
  );
  const trainRaw = await fs.readFile(path.join(ROOT_DIR, 'data_kolmo_v1', 'train.jsonl'), 'utf8');
  const validRaw = await fs.readFile(path.join(ROOT_DIR, 'data_kolmo_v1', 'valid.jsonl'), 'utf8');
  const trainLines = trainRaw.trim().split('\n').filter(Boolean);
  const validLines = validRaw.trim().split('\n').filter(Boolean);
  const totalRows = trainLines.length + validLines.length;

  assert.equal(manifest.khr3Version, '0.31.0');
  assert.ok(totalRows >= 3500, `Expected >= 3,500 verified kolmo/v1 rows, found ${totalRows}`);
  assert.ok(validLines.length >= 250, `Expected >= 250 validation rows, found ${validLines.length}`);
  assert.equal(manifest.totalVerifiedRows, totalRows);
  assert.equal(manifest.trimeshCollidersCount, 0);
  assert.equal(manifest.baseAssetIdLeakageCount, 0);

  // Check 12/12 salvaged garage, 15/15 salvaged armory, 70/70 Rust C12, and 6/6 polyglot archetypes
  const srcStats = manifest.sourceBreakdown.nodeGlbVerificationBySource;
  assert.equal(srcStats.salvaged_garage.verifiedOk, 12);
  assert.equal(srcStats.salvaged_armory.verifiedOk, 15);
  assert.equal(srcStats.rust_c12_kit.verifiedOk, 70);
  assert.equal(srcStats.polyglot_archetype.verifiedOk, 6);

  const seenIds = new Set();
  const trainBaseIds = new Set();
  const validBaseIds = new Set();
  const formatsSeen = new Set();
  const sampleToLiveVerify = [];
  const perKeySampleCount = new Map();

  for (const [splitName, lines] of [['train', trainLines], ['valid', validLines]]) {
    for (let i = 0; i < lines.length; i++) {
      const row = JSON.parse(lines[i]);
      assert.ok(!seenIds.has(row.id), `Duplicate row ID across data_kolmo_v1: ${row.id}`);
      seenIds.add(row.id);
      assert.ok(row.baseAssetId, `Missing baseAssetId on ${row.id}`);
      if (splitName === 'train') trainBaseIds.add(row.baseAssetId);
      else validBaseIds.add(row.baseAssetId);

      assert.equal(row.messages.length, 3, `${splitName}#${i} must have 3 ChatML messages`);
      assert.equal(row.trimeshColliders, 0, `${row.id} has trimesh colliders`);
      assert.equal(row.reward, 1.0);
      assert.ok(row.bodies >= 1 && row.colliders >= 1, `${row.id} missing physics bodies/colliders`);
      formatsSeen.add(row.completionFormat);

      const sampleKey = `${splitName}:${row.source}:${row.completionFormat}`;
      const c = perKeySampleCount.get(sampleKey) ?? 0;
      if (c < 4) {
        perKeySampleCount.set(sampleKey, c + 1);
        sampleToLiveVerify.push(row);
      }
    }
  }

  for (const bid of validBaseIds) {
    assert.ok(!trainBaseIds.has(bid), `baseAssetId split leakage detected: ${bid}`);
  }
  assert.ok(formatsSeen.has('kolmo-v1-yaml'), 'Expected kolmo-v1-yaml completions');
  assert.ok(formatsSeen.has('khr-cad-json'), 'Expected khr-cad-json completions');

  // Live compileCadDocument + analyzeGeometry + toGlb(true) + validateKhrGlb across stratified sample
  for (const row of sampleToLiveVerify) {
    const rep = await verifyCadCodeString(row.messages[2].content, {
      expectedBoundsMm: row.boundsMm,
      expectedMinYMm: row.minYMm,
      minYToleranceMm: 2.5,
      boundsToleranceRatio: 0.05,
      allowMultiIsland: true,
      skipZFightCheck: true,
      allowDuplicateTriangles: true,
      maxTriangles: 80000,
    });
    assert.equal(rep.ok, true, `${row.id} failed live GLB round-trip: ${rep.issues.join('; ')}`);
    assert.equal(rep.trimeshColliders, 0);
    assert.equal(rep.reward, 1.0);
  }
});

test('7. CLI stdin batch RLVR scorer handles mixed kolmo/v1 YAML, KhrCadDocument JSON, and ESM in one batch', async () => {
  const kolmoValidRaw = await fs.readFile(path.join(ROOT_DIR, 'data_kolmo_v1', 'valid.jsonl'), 'utf8');
  const esmValidRaw = await fs.readFile(path.join(ROOT_DIR, 'data', 'valid.jsonl'), 'utf8');
  const kolmoRows = kolmoValidRaw.trim().split('\n').map((l) => JSON.parse(l));
  const esmRow = JSON.parse(esmValidRaw.trim().split('\n')[0]);

  const yamlRow = kolmoRows.find((r) => r.completionFormat === 'kolmo-v1-yaml');
  const jsonRow = kolmoRows.find((r) => r.completionFormat === 'khr-cad-json');
  assert.ok(yamlRow && jsonRow, 'Expected both YAML and KhrCadDocument JSON rows in data_kolmo_v1/valid.jsonl');

  const mixedBatch = [
    {
      code: yamlRow.messages[2].content,
      options: {
        expectedBoundsMm: yamlRow.boundsMm,
        expectedMinYMm: yamlRow.minYMm,
        minYToleranceMm: 2.5,
        allowMultiIsland: true,
        skipZFightCheck: true,
      },
    },
    {
      code: jsonRow.messages[2].content,
      options: {
        expectedBoundsMm: jsonRow.boundsMm,
        expectedMinYMm: jsonRow.minYMm,
        minYToleranceMm: 2.5,
        allowMultiIsland: true,
        skipZFightCheck: true,
        allowDuplicateTriangles: true,
      },
    },
    {
      code: esmRow.messages[2].content,
      options: { expectedBoundsMm: esmRow.boundsMm },
    },
  ];

  const proc = spawnSync(process.execPath, [path.join(ROOT_DIR, 'src', 'verify.mjs'), '--stdin'], {
    cwd: ROOT_DIR,
    input: mixedBatch.map((x) => JSON.stringify(x)).join('\n'),
    encoding: 'utf8',
  });
  assert.equal(proc.status, 0, proc.stderr);
  const reports = proc.stdout.trim().split('\n').map((l) => JSON.parse(l));
  assert.equal(reports.length, 3);
  for (const rep of reports) {
    assert.equal(rep.ok, true, `Issues: ${(rep.issues ?? []).join('; ')}`);
    assert.equal(rep.reward, 1.0);
  }
});
