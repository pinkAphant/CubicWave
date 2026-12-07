#!/usr/bin/env python3
"""Unit tests for the v6 dataset pipeline and anti-reward-hacking Dr.GRPO verifier.

Covers all four architectural traps:
- Trap A: Sandflow `entry -> def build():` AST normalization preserving `s3d.local`/`s3d.transform`.
- Trap B: `Sandflow/sand3d-nature` ground/turf detection and explicit affirmative prompt tagging.
- Trap C: Dr.GRPO anti-reward-hacking (`two_box_hinge_hack` penalty, solid-proxy-brick block, full 1.0 on genuine multi-part CAD).
- Trap D: Intentional `1 mm` Rapier `*_lock` compound-collider joint preservation & standalone inlining of Kimi's 15-joint `c12_elevator_3x3`.
"""
from __future__ import annotations

import ast
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "sand3d"))

import grpo_reward_v6 as grpo
import inline_sand3d_ast as isa
import kolmogorov_mini3d as m3d

BANNED_NEGATIVE_RE = re.compile(
    r"\b(never|don't|do not|cannot|can't|avoid|prohibited|forbidden)\b", re.IGNORECASE
)


class TestTrapASandflowEntry(unittest.TestCase):
    def test_rename_simple_entry_preserves_local_and_transform(self) -> None:
        src = '''import sand3d as s3d

def drawer_shuttle_inspection():
    base = s3d.material(s3d.box("base", 400, 300, 120), "oak", "#7c5838")
    drawer = s3d.material(s3d.box("drawer", 340, 260, 80), "pine", "#b89060")
    s3d.transform(drawer, z=20)
    f1 = s3d.local(base, at=(0, -150, 60))
    s3d.joint("slide_drawer", drawer, on=f1, kind="prismatic", axis="Y", range=(0, 220))
    return s3d.assembly("drawer_shuttle", base, drawer)

if __name__ == "__main__":
    s3d.export(drawer_shuttle_inspection(), "out.glb")
'''
        out = isa.normalize_sandflow_entry(src, "drawer_shuttle_inspection")
        self.assertIsNotNone(out)
        assert out is not None
        self.assertIn("def build():", out)
        self.assertIn("s3d.local(", out)
        self.assertIn("s3d.transform(", out)
        self.assertNotIn('__name__', out)
        ast.parse(out)

    def test_default_arg_entry_callable_with_zero_args(self) -> None:
        src = '''import sand3d as s3d

def alien_river_pocket_watch(seed=0):
    body = s3d.material(s3d.cylinder("case", 54, 14), "brass", "#c8a040")
    return s3d.assembly("watch", body)
'''
        out = isa.normalize_sandflow_entry(src, "alien_river_pocket_watch")
        self.assertIsNotNone(out)
        assert out is not None
        self.assertIn("def build(seed=0):", out)
        ast.parse(out)

    def test_internally_referenced_entry_wraps_cleanly(self) -> None:
        src = '''import sand3d as s3d

def folding_screen():
    panel = s3d.material(s3d.box("panel", 600, 30, 1800), "oak", "#6e4c2e")
    return s3d.assembly("screen", panel)

ALIAS = folding_screen
'''
        out = isa.normalize_sandflow_entry(src, "folding_screen")
        self.assertIsNotNone(out)
        assert out is not None
        self.assertIn("def folding_screen():", out)
        self.assertIn("def build():\n    return folding_screen()", out)
        ast.parse(out)


class TestTrapBNatureGroundTagger(unittest.TestCase):
    def test_tags_ground_code_affirmatively(self) -> None:
        prompt = "Stylized mossy pine stump with bracket mushrooms"
        code = "def make_ground():\n    pass\nground = make_ground()\ns3d.snap(ground, z=0)\n"
        tagged, has_g = isa.detect_and_tag_nature_ground(prompt, code)
        self.assertTrue(has_g)
        self.assertIn(isa.NATURE_GROUND_TAG, tagged)
        self.assertIsNone(BANNED_NEGATIVE_RE.search(tagged))

    def test_tags_ground_prompt_keywords(self) -> None:
        prompt = "Cluster of ferns growing from a bare soil mound"
        code = "def build():\n    pass\n"
        tagged, has_g = isa.detect_and_tag_nature_ground(prompt, code)
        self.assertTrue(has_g)
        self.assertIn(isa.NATURE_GROUND_TAG, tagged)

    def test_standalone_organic_prop_untagged(self) -> None:
        prompt = "Faceted low-poly oak acorn lantern with brass suspension ring"
        code = "def build():\n    cap = s3d.cone('cap', 120, 60)\n    return cap\n"
        tagged, has_g = isa.detect_and_tag_nature_ground(prompt, code)
        self.assertFalse(has_g)
        self.assertEqual(tagged, prompt)


class TestTrapCGrpoAntiHack(unittest.TestCase):
    def test_two_box_hinge_cheat_penalized(self) -> None:
        cheat_code = '''import sand3d as s3d
def build():
    frame = s3d.material(s3d.box("frame", 900, 120, 2100), "oak", "#7c5838")
    leaf = s3d.material(s3d.at(s3d.box("leaf", 860, 44, 2040), y=-82), "oak", "#9b6d42")
    s3d.joint("door_leaf", leaf, on=s3d.bbox(frame, "-X-Y"), axis="Z", range=(0, 90))
    return s3d.assembly("cheat_door", frame, leaf)
'''
        metrics = {
            "exec_ok": True,
            "problems": [],
            "part_count": 2,
            "tri_count": 24,
            "fill_ratio": 0.34,
        }
        spec = {
            "prompt": "Panelled oak entry door with recessed stiles, brass handle, and hinged leaf",
            "joints": ["door_leaf"],
            "ref_part_count": 10,
            "ref_tris": 420,
            "ref_fill_ratio": 0.22,
            "tri_budget": 1200,
        }
        res = grpo.score_metrics_bundle(metrics, spec, cheat_code)
        self.assertEqual(res["breakdown"]["s5_structural_fidelity"], -0.15)
        self.assertLessEqual(res["reward"], 0.65)
        self.assertTrue(any("two_box_hinge_hack" in r for r in res["reasons"]))

    def test_solid_outer_bbox_proxy_brick_blocked(self) -> None:
        brick_code = '''import sand3d as s3d
def build():
    tbl = s3d.material(s3d.box("prep_table", 1800, 750, 900), "brushed_steel", "#c4c9ce")
    return s3d.assembly("diner_stainless_prep_table", tbl)
'''
        metrics = {
            "exec_ok": True,
            "problems": [],
            "part_count": 1,
            "tri_count": 12,
            "fill_ratio": 0.96,
        }
        spec = {
            "prompt": "Commercial diner stainless prep table with four tubular legs and undershelf",
            "joints": [],
            "tri_budget": 1200,
        }
        res = grpo.score_metrics_bundle(metrics, spec, brick_code)
        self.assertEqual(res["breakdown"]["s3_connectivity_and_zfight"], 0.0)
        self.assertLessEqual(res["reward"], 0.55)
        self.assertTrue(any("solid_brick_fill" in r for r in res["reasons"]))

    def test_genuine_multipart_articulated_door_gets_full_1_0(self) -> None:
        good_code = '''import sand3d as s3d
def build():
    lp = s3d.material(s3d.at(s3d.box("left_pier", 1000, 200, 3000), x=-1000), "concrete", "#d8d4cc")
    rp = s3d.material(s3d.at(s3d.box("right_pier", 1000, 200, 3000), x=1000), "concrete", "#d8d4cc")
    hd = s3d.material(s3d.at(s3d.box("lintel", 1000, 200, 800), z=2200), "concrete", "#d8d4cc")
    jb_l = s3d.material(s3d.at(s3d.chamfer(s3d.box("jamb_l", 60, 210, 2200), 6), x=-470), "oak", "#6e4b2e")
    jb_r = s3d.material(s3d.at(s3d.chamfer(s3d.box("jamb_r", 60, 210, 2200), 6), x=470), "oak", "#6e4b2e")
    jb_t = s3d.material(s3d.at(s3d.box("jamb_top", 1000, 210, 60), z=2140), "oak", "#6e4b2e")
    panel = s3d.material(s3d.cut(s3d.box("leaf_body", 860, 44, 2120), s3d.at(s3d.box("recess", 600, 12, 800), y=-20, z=1000)), "oak", "#8e623d")
    knob = s3d.material(s3d.at(s3d.cylinder("knob", 48, 56), x=340, y=-50, z=1020), "brass", "#c8a040")
    leaf = s3d.group("door_leaf", panel, knob)
    s3d.at(leaf, y=-40, z=10)
    s3d.joint("door_leaf", leaf, on=s3d.bbox(jb_l, "+X-Y"), axis="Z", range=(0, 95))
    return s3d.assembly("entry_door", lp, rp, hd, jb_l, jb_r, jb_t, leaf)
'''
        metrics = {
            "exec_ok": True,
            "problems": [],
            "part_count": 8,
            "tri_count": 360,
            "fill_ratio": 0.24,
        }
        spec = {
            "prompt": "Arched oak entry door with chamfered jambs, recessed panel, and cylindrical brass knob",
            "joints": ["door_leaf"],
            "ref_part_count": 8,
            "ref_tris": 340,
            "ref_fill_ratio": 0.22,
            "tri_budget": 1500,
        }
        res = grpo.score_metrics_bundle(metrics, spec, good_code)
        self.assertEqual(res["reward"], 1.0, msg=f"Expected 1.0, got {res}")


class TestTrapDLockJointsAndInliner(unittest.TestCase):
    def test_is_lock_joint(self) -> None:
        self.assertTrue(grpo.is_lock_joint("lift_cab_back_lock"))
        self.assertTrue(grpo.is_lock_joint("cab_wall_lock_left"))
        self.assertFalse(grpo.is_lock_joint("lift_door_left"))

    def test_inline_and_compile_elevator_preserves_15_joints_including_locks(self) -> None:
        prog = ROOT / "sand3d" / "programs" / "c12_elevator_3x3.py"
        code = isa.inline_cubicwave_program(prog)
        self.assertIsNotNone(code)
        assert code is not None
        self.assertNotIn("c12_elevator_common", code)
        ast.parse(code)

        import importlib.util
        import sand3d as s3d
        from export_khr import export_piece

        with tempfile.TemporaryDirectory() as td:
            fp = Path(td) / "c12_elevator_3x3.py"
            gp = Path(td) / "c12_elevator_3x3.glb"
            fp.write_text(code, encoding="utf-8")
            s3d.empty_scene()
            spec = importlib.util.spec_from_file_location("test_elev", fp)
            assert spec is not None and spec.loader is not None
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            obj = mod.build()
            summary = export_piece(obj, gp, meta=getattr(mod, "PIECE_META", None))
            joints = summary.get("joints", [])
            self.assertEqual(len(joints), 15, msg=f"Expected 15 joints, got {joints}")
            lock_joints = [j for j in joints if grpo.is_lock_joint(j)]
            self.assertGreaterEqual(len(lock_joints), 4, msg=f"Expected *_lock joints preserved, got {joints}")

    def test_inline_json_using_program(self) -> None:
        prog = ROOT / "sand3d" / "programs" / "gas_pump_twin.py"
        if prog.exists():
            code = isa.inline_cubicwave_program(prog)
            self.assertIsNotNone(code)
            assert code is not None
            if "json." in code:
                self.assertIn("import json", code)
            ast.parse(code)

    def test_positive_prose_contract(self) -> None:
        self.assertIsNone(BANNED_NEGATIVE_RE.search(isa.NATURE_GROUND_TAG))
        self.assertIsNone(BANNED_NEGATIVE_RE.search(m3d.LORA_SFT_SYSTEM))


if __name__ == "__main__":
    unittest.main(verbosity=2)
