# Open work, verified 2026-12-30 12:30 local, plus one prompt per task

Audit method: every line below was checked by command, not recalled.
One task per prompt. Each prompt names the repo, the files, the check that proves it, and what done means.
Paste ONE prompt per fresh session. Do not combine them.

## What is actually not done

| # | Repo | State (checked) | Evidence |
|---|------|-----------------|----------|
| 1 | Kolmo `89aa65b` | Version 0.33.0 is pushed but `npm test` is 6 of 12 failing. `tsc --noEmit` is 0 errors. | `npm test` output |
| 2 | Kolmo live | workers.dev still serves the OLD stub. `/api/health` returns `{"app":"kolmo-cad"}`. Real `workerEntry.ts` is not deployed. `cf` is not logged in on the Windows box. | `curl https://kolmo.optimuspi.workers.dev/api/health`, `cf auth whoami` |
| 3 | seedfinder-app `703268b` | WIP commit. Not deployed. Not verified end to end. | commit message, no deploy run |
| 4 | motely-wasm 33.0.0 | NOT on npm. `latest` is 32.3.0. The earlier publish failed on missing auth. jaml-ui is 10.0.0 and cannot move until this publishes. | `npm view motely-wasm dist-tags` |
| 5 | kolmo/v1 model | The 3,750-row dataset exists and verifies. No model has been trained on it. | no run receipt anywhere |
| 6 | Waterbear | 69.2% on 240 prompts. Raw-burst arm is 17.5 points below plain (p=0.039). Autism replies are 24% shorter than soccer replies. No v4 training done. | `waterbear_v3_proxy_240prompt_receipt.json` |
| 7 | tanninOS v0.3.0 | Local only. GitHub repo is archived, push returns 403. A copy lives in `Waterbear/extras/tanninos_shield/tanninos_v03/`. | `gh repo view` |
| 8 | sand3d PRs #81, #82 | Open upstream, no reviews, nothing merged since 1.8.0 on Dec 18. | `gh pr list -R Sandflow-ai/sand3d` |

Verified clean: CubicWave, khr3 (v0.31.0 on npm), Waterbear, MangosteenTV, Motely Party (`665eee3`).
MangosteenTV showed "ahead 49". After fetch and rebase it is level with origin at `30b33ac`. The old head `a54735a` is still in the reflog.

## Why the 6 Kolmo tests fail (root causes, checked)

- `test/multi-vehicle-physics.test.mjs` imports `enableAssemblyColliderHooks`, `getAssemblyWorldRegistry`, `scheduleWheelArchClearance`, `setAssemblyBodyRoot`, `shouldExcludeAssemblyWheelHit`, `unregisterAssemblyBody` from `@pinkaphant/ecctrl/vehicle`. A recursive search of `D:\ecctrl\src`, `D:\ecctrl2\src`, the installed `ecctrl` dist, and `D:\Kolmo\src` finds none of them. The file tests an API that does not exist.
- `test/water-and-exports.test.mjs` imports `DoorTransition` from `@pinkaphant/ecctrl` (not there) and from `@pinkaphant/kolmo/ecs` (class lives in `src/ecs/doorTransition.ts` but `src/ecs/index.ts` does not re-export it).
- `test/cad-studio-and-domains.test.mjs`: `FileReader is not defined` (GLTFExporter binary path needs a browser global in Node) and `Unknown component undefined` at line 84 (`newWorkshop(schema, firstKey)`).
- `test/cars-and-khr.test.mjs` asserts `bundle.collisionFilters === undefined`. `src/cars/garage/rigBundle.ts:251-261` deliberately builds `collisionFilters` (vehicleShell, glazing). Decide which side is right before touching either.
- `test/cars-and-khr.test.mjs` also fails the CarStencil test. Not diagnosed yet.

## Prompts

### Prompt 1 - Kolmo tests (do this first)
```
Repo D:\Kolmo, branch main, HEAD 89aa65b. `npx tsc --noEmit` is 0 errors. `npm test` has 6 of 12 failing.
Do not delete a test to make it pass. Do not write a test that asserts your own output.
For each failing test, open the code under test and decide whether the test or the code is wrong, then fix the wrong side.
1. test/multi-vehicle-physics.test.mjs imports six functions from @pinkaphant/ecctrl/vehicle that exist nowhere (searched D:\ecctrl\src, D:\ecctrl2\src, node_modules ecctrl dist, D:\Kolmo\src). Rewrite it against the real exports of ecctrl 2.0.4-beta.25 (see node_modules/@pinkaphant/ecctrl/dist/vehicle.js export list), or remove it if nothing real is left to test.
2. test/water-and-exports.test.mjs imports DoorTransition from @pinkaphant/ecctrl (does not exist) and from @pinkaphant/kolmo/ecs (class is in src/ecs/doorTransition.ts, not re-exported). Re-export it from src/ecs/index.ts only if the public API should have it; otherwise import the real symbol.
3. test/cad-studio-and-domains.test.mjs: fix "FileReader is not defined" for Node and "Unknown component undefined" at line 84.
4. test/cars-and-khr.test.mjs: src/cars/garage/rigBundle.ts:251-261 builds collisionFilters on purpose. Read how the runtime consumes them and decide whether the assertion at line 44 and line 267 is wrong. Then diagnose the CarStencil failure.
Done means: `npm run typecheck && npm run build && npm run site:build && npm test` all exit 0. Commit after each file that goes green and push to origin main. Report the final test count.
```

### Prompt 2 - Deploy Kolmo (run on the Mac, where cf is logged in)
```
Repo pinkAphant/Kolmo, main. Run: git pull && npm ci && npm run verify && npm run deploy.
Then check that https://kolmo.optimuspi.workers.dev/api/health no longer returns {"app":"kolmo-cad"}, that / loads Workspace, and that /cad loads CadStudio.
If verify fails, stop and report the first failing command and its output. Do not edit code in this task.
```

### Prompt 3 - Publish motely-wasm 33.0.0
```
Repo D:\JimbosAnteMarkupLanguage2 (or the Mac clone). motely-wasm 33.0.0 is not on npm; `npm view motely-wasm dist-tags` shows latest 32.3.0.
Find out why publish failed: run `npm whoami`, check the publish script in Motely.Wasm/package.json, and run the publish. If it needs login or a token, say exactly which command I must run myself.
Done means `npm view motely-wasm version` prints 33.0.0. Then, in a separate step, update jaml-ui to it, run its typecheck, lint and build, commit and push.
```

### Prompt 4 - Finish seedfinder-app party (one thing: verify, do not add features)
```
Repo D:\seedfinder-app, HEAD 703268b (WIP). Goal: community search party runs on Cloudflare PartyServer with a D1 room directory, and a room can be started and found again later.
Run `npm run typecheck && npm run build`, then `node scripts/party-smoke.mjs` against `cf dev`. Check db/schema.sql is applied to a real D1 database and wrangler/cloudflare config binds it.
Fix only what fails those checks. Deploy with `npm run deploy`. Then prove it: create a room, close the tab, reopen the room from the directory.
Commit and push after each passing step.
```

### Prompt 5 - Train the kolmo/v1 model (needs Kaggle or the 4070 Super)
```
Dataset: D:\CubicWave\tools\kolmo_khr3_swarm\khr3_dataset_v031\ (manifest at data_kolmo_v1\manifest.json: 3,750 rows, 0 trimesh, 0 split leakage). Trainer: train/kaggle_qlora_khr3_cad.py.
Run `python train/kaggle_qlora_khr3_cad.py --dry-run --format kolmo-v1` first. Then run SFT with Qwen/Qwen2.5-Coder-3B-Instruct on a Kaggle 2xT4 or the local RTX 4070 Super, `--mode sft --epochs 3 --export-gguf`.
Afterwards sample 100 prompts from valid.jsonl, compile every output with @khr3/cad@0.31.0, and report the fraction that compiles with 0 trimesh and minY = 0. Save the receipt next to the dataset manifest. Do not claim a pass rate you did not measure.
```

### Prompt 6 - Waterbear v4 gap (only after prompts 1 to 5)
```
Repo D:\Waterbear. v3 receipt: extras/data/waterbear_v3_proxy_240prompt_receipt.json. Raw-burst arm 0.575 vs plain 0.75. Autism-arm replies average 524 chars vs 692 for soccer.
Build at least 1,000 chosen/rejected pairs from ketanserin_turns.jsonl where the rejected reply is shorter or softer only because the prompt mentioned autism or contained typos. Retrain with extras/holonomy_fix/local_train_waterbear_4070s.py.
Rerun the 240-prompt suite through extras/tanninos_shield/waterbear_proxy.py. Report arm-by-arm accuracy and mean reply length, before and after, and the McNemar p-values. If the gap does not close, say so.
```
