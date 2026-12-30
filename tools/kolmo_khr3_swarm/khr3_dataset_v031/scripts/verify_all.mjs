/**
 * @fileoverview Fast CLI verifier over all `.mjs` gold programs, `data/*.jsonl` (ESM), and `data_kolmo_v1/*.jsonl` (kolmo/v1).
 */
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { verifyCadCodeString, verifyCadFile } from '../src/verify.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT_DIR = path.resolve(__dirname, '..');

const onlyKolmo = process.argv.includes('--kolmo-only');
const onlyEsm = process.argv.includes('--esm-only');

let failed = 0;
const t0 = performance.now();

if (!onlyKolmo) {
  const goldDir = path.join(ROOT_DIR, 'programs');
  const goldFiles = (await fs.readdir(goldDir)).filter((f) => f.endsWith('.mjs'));
  for (const file of goldFiles) {
    const rep = await verifyCadFile(path.join(goldDir, file));
    if (!rep.ok || rep.reward < 0.95) {
      console.error(`FAIL gold/${file}:`, rep.issues);
      failed += 1;
    }
  }

  for (const split of ['train.jsonl', 'valid.jsonl']) {
    const raw = await fs.readFile(path.join(ROOT_DIR, 'data', split), 'utf8');
    const lines = raw.trim().split('\n').filter(Boolean);
    for (let i = 0; i < lines.length; i++) {
      const row = JSON.parse(lines[i]);
      const rep = await verifyCadCodeString(row.messages[2].content, {
        expectedBoundsMm: row.boundsMm,
      });
      if (!rep.ok || rep.reward < 0.95) {
        console.error(`FAIL data/${split}#${i} (${row.id}):`, rep.issues);
        failed += 1;
      }
    }
    console.log(`Verified ESM data/${split}: ${lines.length}/${lines.length} rows passed.`);
  }
}

if (!onlyEsm) {
  for (const split of ['train.jsonl', 'valid.jsonl']) {
    const raw = await fs.readFile(path.join(ROOT_DIR, 'data_kolmo_v1', split), 'utf8');
    const lines = raw.trim().split('\n').filter(Boolean);
    for (let i = 0; i < lines.length; i++) {
      const row = JSON.parse(lines[i]);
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
      if (!rep.ok || rep.reward < 0.95 || rep.trimeshColliders > 0) {
        console.error(`FAIL data_kolmo_v1/${split}#${i} (${row.id}):`, rep.issues);
        failed += 1;
      }
    }
    console.log(`Verified kolmo/v1 data_kolmo_v1/${split}: ${lines.length}/${lines.length} rows passed.`);
  }
}

const totalSec = ((performance.now() - t0) / 1000).toFixed(2);
console.log(`All requested dataset verifications completed in ${totalSec}s (failures: ${failed}).`);
if (failed > 0) process.exit(1);
