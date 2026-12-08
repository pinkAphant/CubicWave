# Proposal: make the v6 reward actually check connectivity

Repo: CubicWave, at commit `4cffd49`. Written 2026-12-08.
This document makes no claims about outside facts. Every claim below points to a file and line in the repo, or to a command anyone can re-run. Where something is not known, it says so.

## 1. The problem, with evidence

**Claim A: the reward gives 0.25 for connectivity whenever no problem string contains a certain word.**
`tools/grpo_reward_v6.py`, lines 252–258:

```python
has_phys_err = any(
    any(tok in p for tok in ("floating island", "disconnected", "zfight", "wafer"))
    for p in reasons
) or solid_brick
if not has_phys_err:
    breakdown["s3_connectivity_and_zfight"] = 0.25
```

The comment at line 242 says "BVHTree + joint connectivity". This function does no geometry of its own. It only searches the `problems` strings it is given.

**Claim B: the scorer that produces those strings never writes any of those four words.**
`tools/hf_train_sand3d_v6_rlvr.py`, `_BPY_REWARD_SUBPROCESS` (starts at line 121). Its only `problems.append` calls, lines 214–250, write these messages:
`kit_default material`, `duplicate .NNN names`, `world floor Z=…`, `world sorted extents …`, `glb_parse: …`, `joints … != required …`.
None of them contains "floating island", "disconnected", "zfight" or "wafer". So `s3_connectivity_and_zfight` is always 0.25 whenever the code runs.

**Claim C: the overnight wishlist run and the GRPO training both use this scorer.**
- `tools/run_wishlist.py` scores each item through `bench.score_with_breakdown`.
- `tools/bench_v6_gguf_50.py` line 49: `score_with_breakdown` runs `trainer_mod._BPY_REWARD_SUBPROCESS`. Its docstring says it is the "same path as make_rlvr_reward_fn".
- Conclusion, read from the code and not separately measured: GRPO rollouts were never penalised for floating parts.

**Claim D: a working connectivity check already exists in the repo.**
`tools/kolmogorov_mini3d.py`, around lines 353–566: it builds islands per object (AABB plus BVH), adds joint links, and does a flood-fill from the largest island. Any island it cannot reach becomes a `disconnected floating mesh(es) …` problem. `tools/test_kolmogorov_mini3d.py` lines 77 and 114 test that this message fires.

## 2. Measured effect on the overnight run

Data: `renders/wishlist_run/results.jsonl` (2,265 rows) and `renders/wishlist_run/accepted/*.py` (1,546 files with reward ≥ 0.85).

Method: each accepted program was run with `bpy` 5.2.5 and `sand3d` 1.7.0, the versions copied from the repo's `.venv-sand3d`. For every mesh object I computed its world-space AABB. Two objects counted as connected if their AABBs overlap or come within 1 mm on all three axes, and connected groups were merged with union-find.

This is a **lower bound** on disconnection. If two AABBs don't touch, the meshes can't touch. Touching AABBs do not prove the meshes touch.

Result (per-item data in `.zwork/islands.jsonl`):

| Islands | Programs |
|---|---|
| 1 | 1,062 |
| 2 | 223 |
| 3 | 92 |
| 4 | 68 |
| 5 or more | 101 |

Disconnected (2 or more islands): **484 of 1,546 (31.3%)**. All 484 got `s3_connectivity_and_zfight = 0.25` in `results.jsonl`.

Example: `xmas_snowman_inflatable_arch` got reward 1.0 with no reasons listed. Its 4 islands are the left snowman, the right snowman, `overhead_arch_beam` and `inflatable_blower_box`.

Limits:
- Some multi-island items may be meant to be separate, for example prompts asking for a "pair" or a "set". This was not checked.
- I looked at a contact sheet of 36 randomly chosen accepted items (seed 2026). About two-thirds clearly look like their name. That is one person's eyeball judgement, not a metric.

## 3. Unrelated finding: 1,189 items have no result row

- The queue `docs/metropolis-work-orders/mega_wishlist_queue.jsonl` has 3,599 items.
- 145 were skipped because they already exist in `out_sand3d_hf/`.
- 2,265 have a row in `results.jsonl`.
- **1,189 have no row.**

`tools/run_wishlist.py` prints `server error` and `continue`s without writing a row when the model server's HTTP request fails. That fits the gap, but **the cause is not confirmed**: I found no log of that run.

Because the script resumes from `results.jsonl`, running it again will retry exactly these items.

## 4. Proposed change

**Phase 1: make the scorer report floating parts (small change, quick to score).**
Inside the per-object loop in `_BPY_REWARD_SUBPROCESS`, which already walks every world-space vertex:
1. Record a world AABB for each object.
2. Union objects whose AABBs are within `tol = 0.5 mm`. Also union bodies linked by an exported joint, so hinged and sliding parts are not flagged.
3. If there is more than one group, add
   `disconnected floating mesh(es): <names of every group except the largest, up to 6>`.
   The existing token match in `grpo_reward_v6.py` picks this up, so that file does not change.

**Phase 2: later, a stricter check.** Replace the AABB test with the BVH overlap test from `kolmogorov_mini3d.py`, to catch parts whose boxes touch but whose surfaces don't. This needs a timing check first, because rollouts have a 25-second timeout (`bench_v6_gguf_50.py` line 59).

**Decision for the owner (not made here):** should prompts that ask for several separate objects be exempt? If so, which words in the prompt mark them?

## 5. Acceptance criteria (measured, not asserted)

1. **Re-score the 1,546 accepted items with the patched scorer.**
2. **Expected for `xmas_snowman_inflatable_arch`:**
   - The connectivity score drops to 0.
   - Structural fidelity is cut to 25%, from 0.25 to 0.0625.
   - Total reward = 0.15 + 0.20 + 0 + 0.15 + 0.0625 = **0.5625**, which is below the 0.85 cutoff.
3. **Regression check:** none of the 1,062 single-island items should change score. Any that do get listed and looked at.
4. **The newly flagged set should match the 484 found in section 2** (a phase-1 AABB check should match exactly). Any difference gets listed.
5. **Visual check:** before vs. after contact sheets of 36 newly rejected and 36 still accepted items, rendered from the program files, so people can judge by eye. No headless pass/fail tests are written for this.

## 6. Out of scope

- No retraining is proposed until criteria 1–5 have been checked.
- No changes to the 1,546 program files. No deletions.
