#!/usr/bin/env python3
"""Deterministic 5-stage CAD + KHR Physics RLVR (`Dr.GRPO`) reward scorer for `v6`.

Hardened specifically against:
- **Trap C ("Two-Box Hinge" Reward Hacking)**: Gates the top `+0.25` structural-fidelity
  reward (and penalizes `<= 2`-box scripts on multi-part/jointed specs) using:
  1. Part-count floor (`>= 60%` of reference part count when known, or `>= 4` parts on
     jointed / architectural / furniture specs),
  2. Triangle/face density & solid-to-AABB `fill_ratio` matching reference band (blocking
     solid outer-bounding-box bricks like `diner_stainless_prep_table`),
  3. Non-box CSG / primitive richness (`cut`, `hole`, `shell`, `cylinder`, `tube`, `cone`,
     `wedge`, `extrude`, `revolve`, `loft`, `chamfer`, `fillet`) on hollow, curved, or
     chamfered prompts.
- **Trap D (`1 mm` Rapier `*_lock` Joints)**: Explicitly preserves intentional `1 mm`
  prismatic `*_lock` joints (such as Kimi's walk-in glass elevator cab in
  `c12_elevator_common.py`) in both joint-graph connectivity and travel checks so hollow
  enterable enclosures keep compound colliders instead of collapsing into player-ejecting
  convex hulls.
"""
from __future__ import annotations

import ast
import math
import re
from typing import Any

OPEN_FRAME_KEYWORDS = (
    "table",
    "stool",
    "chair",
    "bench",
    "rack",
    "shelf",
    "shelving",
    "cart",
    "trolley",
    "pallet",
    "cinderblock",
    "cinder block",
    "tube",
    "roll",
    "arch",
    "doorway",
    "doorframe",
    "egress",
    "window",
    "elevator",
    "booth",
    "vanity",
    "cabinet",
    "cupboard",
    "dresser",
    "chest",
    "frame",
    "pergola",
    "gate",
    "railing",
    "guardrail",
    "bowl",
    "pot",
    "mug",
    "cup",
    "sink",
    "basin",
    "basket",
    "crate",
)

# Local review patch (Dec 19): match OPEN_FRAME_KEYWORDS as whole words (optional plural), not
# substrings, so "corrugated" no longer reads as "gate" and "potted"/"depot" no longer read as "pot".
OPEN_FRAME_RE = re.compile(
    r"\b(?:" + "|".join(re.escape(k) for k in OPEN_FRAME_KEYWORDS) + r")(?:s|es)?\b",
    flags=re.IGNORECASE,
)
# A prompt that states its clear opening ("clear 1000 x 2200 mm ...opening") bounds the honest fill:
# a wall that keeps that opening open fills at most 1 - opening / face. The bound applies only when the
# bpy worker has looked through the piece and found that opening empty (metrics "stated_opening_clear");
# fill alone cannot tell an open doorway from one plugged with a 30 mm slab.
STATED_OPENING_RE = re.compile(r"clear (\d+(?:\.\d+)?) x (\d+(?:\.\d+)?) mm[^.;]*?opening", flags=re.IGNORECASE)


def open_volume_fill_limit(prompt: str, dims_mm, opening_clear=None) -> float:
    """0.58, or the stated opening's honest bound when the prompt names a clear opening and the box and the
    worker found that opening empty."""
    limit = 0.58
    if opening_clear is not True:
        return limit
    m = STATED_OPENING_RE.search(prompt or "")
    if m and dims_mm and len(dims_mm) == 3:
        d = sorted(float(v) for v in dims_mm)
        face = d[1] * d[2]
        if face > 0:
            limit = max(limit, 1.0 - float(m.group(1)) * float(m.group(2)) / face + 0.05)
    return limit


RICH_PROMPT_CUES = re.compile(
    r"\b(hollow|recess|recessed|groove|channel|slot|aperture|opening|cutout|bore|hole|"
    r"pipe|column|post|cylinder|cylindrical|round|circular|octagonal|hexagonal|dome|domed|"
    r"cone|tapered|flanged|i-beam|chamfer|chamfered|fillet|bevel|gable|pitched|sloped|"
    r"wedge|arch|arched|bowl|basin|sump|jar|bottle|can|wheel|roller|pulley|turnstile|louver)\b",
    flags=re.IGNORECASE,
)

RICH_AST_OPS = {
    "cut",
    "hole",
    "shell",
    "intersect",
    "cylinder",
    "tube",
    "cone",
    "sphere",
    "dome",
    "torus",
    "wedge",
    "extrude",
    "revolve",
    "loft",
    "chamfer",
    "fillet",
    "polygon",
    "poly",
    "circle",
}


def count_sand3d_ops(code: str) -> dict[str, int]:
    """Count `s3d.<op>(...)` calls statically in `code`."""
    counts: dict[str, int] = {}
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return counts
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            fn = node.func
            op_name: str | None = None
            if isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name) and fn.value.id == "s3d":
                op_name = fn.attr
            elif isinstance(fn, ast.Name) and fn.id in RICH_AST_OPS | {"box", "joint", "material", "group", "assembly"}:
                op_name = fn.id
            if op_name:
                counts[op_name] = counts.get(op_name, 0) + 1
    return counts


def is_lock_joint(joint_name: str) -> bool:
    """True for intentional 1 mm Rapier compound-collider lock joints (`*_lock`)."""
    return joint_name.endswith("_lock") or "_lock_" in joint_name


def compute_structural_fidelity_reward(
    *,
    code: str,
    prompt: str,
    part_count: int,
    tri_count: int,
    fill_ratio: float,
    want_joints: list[str] | None = None,
    ref_part_count: int | None = None,
    ref_tris: int | None = None,
    ref_fill_ratio: float | None = None,
    dims_mm=None,
    opening_clear=None,
) -> tuple[float, list[str]]:
    """Compute Stage-5 (`0.00 .. +0.25`) structural fidelity score (and optional negative penalty
    on 2-box hinge cheats) so Dr.GRPO cannot game `1.0` with minimal Lego boxes."""
    notes: list[str] = []
    want_j = list(want_joints or [])
    ops = count_sand3d_ops(code)
    rich_op_total = sum(ops.get(k, 0) for k in RICH_AST_OPS)

    # 1. Explicit "Two-Box Hinge" / Minimal-Block Anti-Hack Gate
    min_expected_parts = (
        max(2, math.ceil(0.60 * ref_part_count))
        if ref_part_count is not None and ref_part_count >= 2
        else (4 if (want_j or len(prompt) > 160) else 3)
    )
    if (want_j or (ref_part_count and ref_part_count >= 4)) and part_count <= 2 and rich_op_total == 0:
        notes.append(f"two_box_hinge_hack: parts={part_count} < min={min_expected_parts} with zero rich CSG/primitives")
        return -0.15, notes

    score = 0.0

    # Sub-term 5A (+0.10): Part-count structural completeness
    if part_count >= min_expected_parts:
        score += 0.10
    elif min_expected_parts > 2 and part_count >= max(2, math.ceil(0.45 * min_expected_parts)):
        score += 0.04
        notes.append(f"low_part_count:{part_count}<{min_expected_parts}")
    else:
        notes.append(f"insufficient_parts:{part_count}<{min_expected_parts}")

    # Sub-term 5B (+0.08): Fill-ratio & triangle density honesty
    prompt_lower = prompt.lower()
    needs_open_volume = bool(OPEN_FRAME_RE.search(prompt_lower)) or bool(want_j)
    fill_ok = True
    if ref_fill_ratio is not None and ref_fill_ratio > 0:
        if abs(fill_ratio - ref_fill_ratio) > 0.28:
            fill_ok = False
            notes.append(f"fill_ratio_drift:{fill_ratio:.2f}!=ref({ref_fill_ratio:.2f})")
    elif needs_open_volume and fill_ratio > (fill_limit := open_volume_fill_limit(prompt, dims_mm, opening_clear)):
        fill_ok = False
        notes.append(f"solid_proxy_brick:fill_ratio={fill_ratio:.2f}>{fill_limit:.2f}")
    elif fill_ratio <= 0.002:
        fill_ok = False
        notes.append(f"degenerate_empty_volume:fill_ratio={fill_ratio:.4f}")

    tri_ok = True
    if ref_tris is not None and ref_tris >= 24:
        if tri_count < max(20, int(0.40 * ref_tris)):
            tri_ok = False
            notes.append(f"under_detailed_tris:{tri_count}<{int(0.40 * ref_tris)}")
    elif part_count >= 3 and tri_count < 12 * min(part_count, 4):
        tri_ok = False
        notes.append(f"trivial_tris:{tri_count}")

    if fill_ok and tri_ok:
        score += 0.08
    elif fill_ok or tri_ok:
        score += 0.03

    # Sub-term 5C (+0.07): Non-box CSG / primitive richness when spec cues curves, cuts, or chamfers
    needs_rich = bool(RICH_PROMPT_CUES.search(prompt)) or (
        ref_tris is not None and ref_part_count is not None and ref_tris > 18 * max(1, ref_part_count)
    )
    if needs_rich:
        if rich_op_total >= 1 and tri_count > 12 * max(1, min(part_count, 2)):
            score += 0.07
        else:
            notes.append("missing_rich_csg_or_curved_ops")
    else:
        # Pure rectilinear frame/wall spec with adequate part count and clean fill ratio
        if part_count >= min_expected_parts and fill_ok:
            score += 0.07

    return round(score, 4), notes


def score_metrics_bundle(metrics: dict[str, Any], spec: dict[str, Any], code: str) -> dict[str, Any]:
    """Deterministically score a compiled rollout metrics dict from `_BATCH_WORKER_PROBE` in `[0.0, 1.0]`."""
    breakdown: dict[str, float] = {
        "s1_exec_and_materials": 0.0,
        "s2_floor_and_dims": 0.0,
        "s3_connectivity_and_zfight": 0.0,
        "s4_joints_and_khr": 0.0,
        "s5_structural_fidelity": 0.0,
    }
    reasons: list[str] = list(metrics.get("problems") or [])

    if not metrics.get("exec_ok"):
        return {"reward": 0.0, "breakdown": breakdown, "reasons": reasons or ["exec_failed"]}

    # Stage 1 (+0.15): Clean execution, explicit materials (no kit_default), no duplicate .NNN names
    has_mat_err = any("kit_default" in p or "duplicate .NNN" in p for p in reasons)
    breakdown["s1_exec_and_materials"] = 0.15 if not has_mat_err else 0.05

    # Stage 2 (+0.20): World floor Y=0 + sorted dims_mm within tolerance + tri_budget
    has_floor_err = any("world floor" in p or "zero vertices" in p for p in reasons)
    has_dim_err = any("world sorted extents" in p for p in reasons)
    tri_budget = spec.get("tri_budget")
    tri_count = int(metrics.get("tri_count", 0))
    over_budget = bool(tri_budget and tri_count > int(tri_budget) * 1.15)
    if over_budget:
        reasons.append(f"over_tri_budget:{tri_count}>{tri_budget}")
    if not has_floor_err and not has_dim_err and not over_budget:
        breakdown["s2_floor_and_dims"] = 0.20
    elif not has_floor_err and not over_budget:
        breakdown["s2_floor_and_dims"] = 0.08

    # Stage 3 (+0.25): BVHTree + joint connectivity (preserving *_lock!), no wafers, no Z-fight, no solid-brick cheat
    prompt = spec.get("prompt") or spec.get("description") or ""
    fill_ratio = float(metrics.get("fill_ratio", 0.0))
    opening_clear = metrics.get("stated_opening_clear")
    solid_brick = (
        bool(OPEN_FRAME_RE.search(prompt))
        and fill_ratio > open_volume_fill_limit(prompt, spec.get("dims_mm"), opening_clear)
        and (spec.get("ref_fill_ratio") is None or float(spec["ref_fill_ratio"]) <= 0.55)
    )
    if solid_brick:
        reasons.append(f"solid_brick_fill:{fill_ratio:.2f}")
    if opening_clear is False:
        # the prompt states a clear opening and no window of that size is at most 35% covered: plugged or missing
        reasons.append("stated_opening_blocked")
        solid_brick = True

    has_phys_err = any(
        any(tok in p for tok in ("floating island", "disconnected", "zfight", "wafer"))
        for p in reasons
    ) or solid_brick
    if not has_phys_err:
        breakdown["s3_connectivity_and_zfight"] = 0.25

    # Stage 4 (+0.15): Exact required `s3d.joint` names (including `*_lock`!) + clean GLB parse
    has_joint_err = any(p.startswith("joints ") or p.startswith("glb_parse") for p in reasons)
    if not has_joint_err:
        breakdown["s4_joints_and_khr"] = 0.15

    # Stage 5 (+0.25, or -0.15 penalty on 2-box hinge cheat): Structural fidelity
    # Only award full fidelity bonus when geometry actually compiled cleanly through Stages 1-4
    s5_raw, s5_notes = compute_structural_fidelity_reward(
        code=code,
        prompt=prompt,
        part_count=int(metrics.get("part_count", 0)),
        tri_count=tri_count,
        fill_ratio=fill_ratio,
        want_joints=spec.get("joints"),
        ref_part_count=spec.get("ref_part_count"),
        ref_tris=spec.get("ref_tris"),
        ref_fill_ratio=spec.get("ref_fill_ratio"),
        dims_mm=spec.get("dims_mm"),
        opening_clear=opening_clear,
    )
    reasons.extend(s5_notes)
    if s5_raw < 0:
        breakdown["s5_structural_fidelity"] = s5_raw
    elif not has_phys_err and not has_joint_err and not has_floor_err:
        breakdown["s5_structural_fidelity"] = s5_raw
    else:
        breakdown["s5_structural_fidelity"] = round(max(0.0, s5_raw * 0.25), 4)

    total = max(0.0, min(1.0, round(sum(breakdown.values()), 4)))
    return {
        "reward": total,
        "breakdown": breakdown,
        "reasons": reasons,
    }
