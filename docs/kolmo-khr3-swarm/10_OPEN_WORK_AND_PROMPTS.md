# Verified status & remaining external/GPU tasks — 2026-12-30 13:06 local

Audit method: every item below was verified by command and live HTTP check on `2026-12-30`.
Items 1 and 2 from the 12:30 audit (`Kolmo` tests and `Kolmo` production Cloudflare deploy) are now **DONE, VERIFIED, AND LIVE**.

## Shipped & verified clean (`origin/main` / `origin/master`)

| Repo / Target | Commit / Tag | Verified state |
|---|---|---|
| `pinkAphant/Kolmo` (`D:\Kolmo`) | `340ac8e` (`v0.33.0`) | `typecheck` 0 errors, `build` 0 errors, `site:build` 0 errors, `npm test` **16/16 PASS** (5 suites), `workerd` `DRACOLoader`/`KTX2Loader` + `/cad` static asset routing fixed. |
| `kolmo.optimuspi.workers.dev` | Live (`0.33.0`) | `/api/health` returns `{"ok":true,"name":"kolmo","version":"0.33.0","r2":true,"stations":[...]}`; `/` serves `Wildy · Kolmo`; `/cad` serves `Kolmo · Schema CAD` (no 307 loop). |
| `pinkAphant/khr3` (`D:\khr3`) | `bfabcb0` (`v0.31.0` on npm) | All 6 `@khr3/*@0.31.0` packages live on npm (`Publish KHR3` run `52797143246`) + `bfabcb0` implicit-shape promotions synced on `main`. |
| `pinkAphant/Waterbear` (`D:\Waterbear`) | `5dc0d47` | QLoRA v3 + `Q4_K_M`/`Q8_0` GGUFs, `0.0 MB` slice checkpoint fix, non-erasing `TwoChannelARC` + `waterbear_proxy.py`, `tanninos_v03` (`12/12` pytest), `22/22` unit tests, 240-prompt live proxy receipt (`166/240 = 69.2%`), verbatim Dec 30 masking research + primary-source verification. |
| `pinkAphant/CubicWave` (`D:\CubicWave`) | `HEAD` (`origin/main`) | Swarm synthesis (`00_`..`10_`), 14 Rust C12 GLBs (0 SAT collisions, 0 Z-fights), 27 salvaged vehicles/launchers, 2,603 clean GLBs on HF `pifreak/cubicwave-clean-glbs`, pure-Python `sand3d -> @khr3/cad` converter (`2,728/3,057`), `khr3_dataset_v031` (`3,750` `kolmo/v1` YAML/JSON rows + `811` ESM rows = `4,561` verified rows, `7/7` `node --test`). |
| `OptimusPi/JimbosAnteMarkupLanguage` (`D:\JimbosAnteMarkupLanguage2`) | `35097ba` | `Motely.Party` + `PartyTests.cs` (`0bc5c3b`), `.NET 11` WASM interop patch (`665eee3`), `Motely.Web` bumped to `motely-wasm ^33.0.0` (`35097ba`). |
| `OptimusPi/JackOS` (`D:\JackOS`) | `83c02b8` | `partysocket` Search Party live find streaming (`lib/partyShare.ts`) + `motely-wasm ^33.0.0`, `tsc` + Vite build clean. |
| `OptimusPi/jaml-ui` (`D:\jaml-ui`) | `6b47fe7` | Bumped to `motely-wasm ^33.0.0` on `origin/master`. |
| `OptimusPi/seedfinder-app` (`D:\seedfinder-app`) | `e6a8c86` | Cloudflare `PartyServer` Durable Object + D1 room directory + static `web` workspace + `motely-wasm ^33.0.0` pushed to `origin/main`. |
| `MangosteenTV` (`D:\MangosteenTV`) | `30b33ac` | Level with `origin/main`. |

## What actually remains (external auth, production cutover, or multi-hour GPU runs)

| # | Target | Exact blocker / remaining step | Evidence |
|---|---|---|---|
| 1 | `motely-wasm@33.0.0` npm publish | Needs interactive npm 2FA OTP (`npm view motely-wasm dist-tags` is still `32.3.0`). Once published, refresh lockfiles in `jaml-ui`, `JackOS`, `seedfinder-app/web`, and `Motely.Web`. | `npm view motely-wasm dist-tags` |
| 2 | `seedfinder.app` production cutover | `D:\seedfinder-app` (`e6a8c86`) is pushed, awaits `motely-wasm@33.0.0` on npm + D1 binding verification + `npm run deploy` production cutover. | `git log -2` in `D:\seedfinder-app` |
| 3 | `kolmo/v1` SFT model training | `3,750`-row dataset (`data_kolmo_v1/manifest.json`) + `train/kaggle_qlora_khr3_cad.py` dry-runs (`Qwen3.5-2B`, `Qwen2.5-Coder-3B`, `Dory2.0-4B`) are verified; full 3-epoch GPU training + 100-prompt `@khr3/cad@0.31.0` compile eval has not been run yet. | `tools/kolmo_khr3_swarm/khr3_dataset_v031/` |
| 4 | `Waterbear v4` raw-burst & length gap | v3 scores `69.2%` (`166/240`) through `waterbear_proxy.py`, with raw-burst `0.575` vs plain `0.750` (`p=0.039`) and autism-arm replies `524` vs `692` chars; needs 1,000+ length/register-invariant DPO/ORPO pairs + RTX 4070S retrain. | `Waterbear/extras/data/waterbear_v3_proxy_240prompt_receipt.json` |
| 5 | `tanninOS v0.3.0` standalone repo | `pinkAphant/tanninOS` is archived on GitHub (HTTP 403 on push); full `v0.3.0` tree is preserved and pushed inside `pinkAphant/Waterbear` (`extras/tanninos_shield/tanninos_v03/`). | GitHub archived flag |
| 6 | `Sandflow-ai/sand3d` PRs #81, #82 | Open upstream awaiting maintainer review; zero downstream blocker since `@khr3/cad@0.31.0` + pure-Python converter run independently. | `gh pr list -R Sandflow-ai/sand3d` |

---

## One-task-per-session prompts for the 4 actionable items

### Prompt 1 — Publish `motely-wasm@33.0.0` (after running OTP command) and refresh consumer lockfiles
First run manually in `D:\JimbosAnteMarkupLanguage2\Motely.Wasm`:
```powershell
npm publish --access=public --ignore-scripts --otp=<code>
```
Then paste into a fresh session:
```
Verify `npm view motely-wasm version` prints `33.0.0`.
Then refresh lockfiles and run full typecheck + build in each consumer repo one by one:
1. D:\jaml-ui (branch master)
2. D:\JackOS (branch main)
3. D:\seedfinder-app (branch main, root + web workspace)
4. D:\JimbosAnteMarkupLanguage2\Motely.Web (branch main)
Commit and push each repo cleanly after its build exits 0.
```

### Prompt 2 — Verify and deploy `seedfinder-app` PartyServer + D1 room directory
```
Repo D:\seedfinder-app, branch main, HEAD e6a8c86. Goal: community Search Party runs on Cloudflare PartyServer with a D1 room directory, and a room can be created and reopened from the directory.
1. Run `npm run typecheck && npm run build`, then run `node scripts/party-smoke.mjs` against local `cf dev`.
2. Verify `db/schema.sql` is applied to the target D1 database and bound in Cloudflare config.
3. Fix only what fails those checks, deploy with `npm run deploy`, verify creating and reopening a room against the live URL, and commit + push any fixes to origin/main.
```

### Prompt 3 — Train the `kolmo/v1` CAD model (Kaggle `2x T4` or local RTX 4070 Super)
```
Dataset: D:\CubicWave\tools\kolmo_khr3_swarm\khr3_dataset_v031\ (or D:\khr3-dataset\data_kolmo_v1\manifest.json: 3,750 verified rows, 0 trimesh, 0 baseAssetId split leakage).
Trainer: D:\CubicWave\tools\kolmo_khr3_swarm\khr3_dataset_v031\train\kaggle_qlora_khr3_cad.py.
1. Run `python train/kaggle_qlora_khr3_cad.py --dry-run --format kolmo-v1`.
2. Run 3-epoch QLoRA SFT with `Qwen/Qwen2.5-Coder-3B-Instruct` (or `Dory2.0-4B`) with `--mode sft --epochs 3 --export-gguf`.
3. Sample 100 prompts from `valid.jsonl`, compile every model output with `@khr3/cad@0.31.0`, measure exact compile rate, 0-trimesh rate, and `minY = 0` rate, and commit the receipt JSON to CubicWave.
```

### Prompt 4 — Close the `Waterbear v4` raw-burst & autism reply-length gap (local RTX 4070 Super)
```
Repo D:\Waterbear. Baseline receipt: extras/data/waterbear_v3_proxy_240prompt_receipt.json (overall 166/240 = 69.2%; raw-burst 0.575 vs plain 0.750; autism-arm mean reply 524 chars vs 692 chars for soccer).
1. Build >= 1,000 chosen/rejected preference pairs where the rejected reply is shorter, hedged, or softened solely because the prompt contains autism/identity terms, typos, or raw-burst phrasing.
2. Train v4 on the local RTX 4070 Super using `extras/holonomy_fix/local_train_waterbear_4070s.py` (with the 0.0 MB slice checkpoint fix) and export Q4_K_M GGUF.
3. Re-run `extras/data/holonomy_eval_suite_v3_240.jsonl` through `extras/tanninos_shield/waterbear_proxy.py` and commit the before/after accuracy, reply-length parity, and McNemar p-value receipt to origin/main.
```
