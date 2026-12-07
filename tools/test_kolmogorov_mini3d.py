"""Unit tests for tools/kolmogorov_mini3d.py."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import kolmogorov_mini3d as m3d  # noqa: E402


class TestKolmogorovMini3D(unittest.TestCase):
    def test_strip_code_fences_and_think(self):
        raw = "<think>\nlet me plan\n</think>\nHere is code:\n```python\nimport sand3d as s3d\ndef build():\n    return s3d.box('b', 100, 100, 100)\n```\n"
        cleaned = m3d.strip_code_fences(raw)
        self.assertTrue(cleaned.startswith("import sand3d as s3d"))
        self.assertIn("def build():", cleaned)
        self.assertNotIn("<think>", cleaned)

    def test_strip_code_fences_ignores_leading_traceback_fence(self):
        raw = (
            "<think>\nfixing error\n</think>\n"
            "Previous error:\n```\nTypeError: box() missing 1 required positional argument: 'h'\n```\n"
            "Fixed program:\n```python\nimport sand3d as s3d\ndef build():\n    return s3d.box('b', 100, 100, 100)\n```\n"
        )
        cleaned = m3d.strip_code_fences(raw)
        self.assertTrue(cleaned.startswith("import sand3d as s3d"))
        self.assertNotIn("TypeError", cleaned)

    def test_collect_local_corpus_and_retrieval(self):
        corpus = m3d.collect_local_corpus()
        self.assertGreater(len(corpus), 250)
        for item in corpus:
            self.assertIn("def build(", item["code"])
        shots = m3d.retrieve_few_shot("fae door hinge", corpus, k=2, require_joints=True)
        self.assertEqual(len(shots), 2)
        for s in shots:
            self.assertTrue(len(s["joints"]) > 0)

    def test_anti_wafer_gate_catches_4mm_wafer(self):
        bad_code = (
            "import sand3d as s3d\n"
            "def build():\n"
            "    base = s3d.material(s3d.box('base_block', 200, 200, 100), 'plastic', color='#334455')\n"
            "    wafer = s3d.at(s3d.material(s3d.box('fake_duct_sticker', 80, 4, 40), 'plastic', color='#111111'), y=-104, z=30)\n"
            "    return s3d.assembly('bad_prop', base, wafer)\n"
        )
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            py = td_path / "bad_prop.py"
            glb = td_path / "bad_prop.glb"
            py.write_text(bad_code)
            res = m3d.run_compile_check(py, glb)
            self.assertFalse(res["ok"])
            self.assertTrue(any("sub-8mm" in p for p in res["problems"]), res["problems"])

    def test_anti_levitation_gate_catches_2mm_air_gap(self):
        levitating_code = (
            "import sand3d as s3d\n"
            "def build():\n"
            "    door = s3d.material(s3d.box('door_panel', 800, 40, 1800), 'painted_metal', color='#C8323C')\n"
            "    handle = s3d.at(s3d.material(s3d.box('door_handle', 120, 24, 30), 'chrome', color='#CFD5DD'), y=-34, z=900)\n"
            "    return s3d.assembly('levitating_door', door, handle)\n"
        )
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            py = td_path / "levitating_door.py"
            glb = td_path / "levitating_door.glb"
            py.write_text(levitating_code)
            res = m3d.run_compile_check(py, glb)
            self.assertFalse(res["ok"])
            self.assertFalse(glb.exists(), "failed compile-check must not leave invalid .glb on disk")
            self.assertTrue(
                any("disconnected floating mesh" in p and "connected AABB" in p for p in res["problems"]),
                res["problems"],
            )

    def test_anti_buried_gate_catches_swallowed_part(self):
        buried_code = (
            "import sand3d as s3d\n"
            "def build():\n"
            "    cap = s3d.material(s3d.box('cap', 160, 160, 100), 'brass', color='#D8A84E')\n"
            "    globe = s3d.at(s3d.material(s3d.sphere('globe', 40), 'light', color='#FFBF4D'), z=20)\n"
            "    return s3d.assembly('buried_lamp', cap, globe)\n"
        )
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            py = td_path / "buried_lamp.py"
            glb = td_path / "buried_lamp.glb"
            py.write_text(buried_code)
            res = m3d.run_compile_check(py, glb)
            self.assertFalse(res["ok"])
            self.assertTrue(any("buried inside" in p for p in res["problems"]), res["problems"])

    def test_joined_floating_island_caught(self):
        joined_float_code = (
            "import sand3d as s3d\n"
            "def build():\n"
            "    base = s3d.material(s3d.box('blender_base', 180, 180, 220), 'painted_metal', color='#C8323C')\n"
            "    rayman_btn = s3d.at(s3d.material(s3d.box('floating_btn', 24, 24, 24), 'plastic', color='#EEEEEE'), x=-160, y=-130, z=120)\n"
            "    merged = s3d.join(base, rayman_btn)\n"
            "    return s3d.assembly('bad_joined_blender', s3d.at(merged, z=0))\n"
        )
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            py = td_path / "bad_joined_blender.py"
            glb = td_path / "bad_joined_blender.glb"
            py.write_text(joined_float_code)
            res = m3d.run_compile_check(py, glb)
            self.assertFalse(res["ok"])
            self.assertTrue(any("disconnected floating mesh" in p for p in res["problems"]), res["problems"])

    def test_coplanar_z_fighting_caught_while_flush_stack_passes(self):
        zfight_code = (
            "import sand3d as s3d\n"
            "def build():\n"
            "    body = s3d.material(s3d.box('cabinet_body', 400, 160, 500), 'steel', color='#88929A')\n"
            "    door = s3d.at(s3d.material(s3d.box('cabinet_door', 200, 160, 480), 'chrome', color='#D8DEE4'), x=-80, z=10)\n"
            "    return s3d.assembly('zfight_cab', body, door)\n"
        )
        flush_stack_code = (
            "import sand3d as s3d\n"
            "def build():\n"
            "    plinth = s3d.material(s3d.box('plinth', 300, 300, 80), 'concrete', color='#808488')\n"
            "    shaft = s3d.at(s3d.material(s3d.box('shaft', 160, 160, 600), 'steel', color='#444B52'), z=80)\n"
            "    return s3d.assembly('clean_bollard', plinth, shaft)\n"
        )
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            py_bad = td_path / "zfight_cab.py"
            glb_bad = td_path / "zfight_cab.glb"
            py_bad.write_text(zfight_code)
            res_bad = m3d.run_compile_check(py_bad, glb_bad)
            self.assertFalse(res_bad["ok"])
            self.assertTrue(any("Z-fighting" in p for p in res_bad["problems"]), res_bad["problems"])

            py_ok = td_path / "clean_bollard.py"
            glb_ok = td_path / "clean_bollard.glb"
            py_ok.write_text(flush_stack_code)
            res_ok = m3d.run_compile_check(py_ok, glb_ok)
            self.assertTrue(res_ok["ok"], res_ok.get("problems"))

    def test_positive_prose_prompts_free_of_pink_elephants(self):
        import re
        banned = re.compile(r"\b(never|don't|do not|cannot|can't|avoid|prohibited|forbidden)\b", re.IGNORECASE)
        sys_md = m3d.SYSTEM_PROMPT_PATH.read_text(encoding="utf-8")
        self.assertIsNone(banned.search(m3d.LORA_SFT_SYSTEM), f"Pink elephant found in LORA_SFT_SYSTEM: {banned.search(m3d.LORA_SFT_SYSTEM)}")
        self.assertIsNone(banned.search(sys_md), f"Pink elephant found in sand3d-kolmogorov-system.md: {banned.search(sys_md)}")

    def test_bvhtree_catches_hollow_ring_floater_and_solid_table_brick(self):
        ring_floater = (
            "import sand3d as s3d\n"
            "def build():\n"
            "    ring = s3d.cut(s3d.at(s3d.material(s3d.box('base_ring', 500, 500, 50), 'steel', color='#333840'), z=0), "
            "s3d.at(s3d.box('ring_hole', 380, 380, 60), z=-5))\n"
            "    post = s3d.at(s3d.material(s3d.cylinder('center_post', 80, 600), 'steel', color='#333840'), z=0)\n"
            "    return s3d.assembly('hollow_ring_bistro', ring, post)\n"
        )
        solid_table = (
            "import sand3d as s3d\n"
            "def build():\n"
            "    brick = s3d.at(s3d.material(s3d.box('table_body', 1200, 700, 760), 'steel', color='#B8C0C8'), z=0)\n"
            "    return s3d.assembly('fake_prep_table', brick)\n"
        )
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            p1, g1 = td_path / "hollow_ring_bistro.py", td_path / "hollow_ring_bistro.glb"
            p1.write_text(ring_floater)
            r1 = m3d.run_compile_check(p1, g1)
            self.assertFalse(r1["ok"])
            self.assertTrue(any("disconnected floating mesh" in p for p in r1["problems"]), r1["problems"])

            p2, g2 = td_path / "fake_prep_table.py", td_path / "fake_prep_table.glb"
            p2.write_text(solid_table)
            r2 = m3d.run_compile_check(p2, g2)
            self.assertFalse(r2["ok"])
            self.assertTrue(any("fill ratio" in p for p in r2["problems"]), r2["problems"])


if __name__ == "__main__":
    unittest.main()
