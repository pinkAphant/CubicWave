"""Focused WO-C12-015 source tests; run with .venv-sand3d/bin/python."""
import importlib.util
import json
from pathlib import Path
import unittest

import bpy
import sand3d as s3d

ROOT = Path(__file__).resolve().parents[2]
PROGRAMS = ROOT / "sand3d" / "programs"


def load(name):
    spec = importlib.util.spec_from_file_location(name, PROGRAMS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BeachStairSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stair = load("c12_stone_stair_3x6")
        cls.rail = load("c12_stone_stair_rail")
        cls.pad = load("c12_stone_stair_end_pad")
        cls.footing = load("c12_stone_stair_footing")
        cls.landing = load("c12_stone_landing_3x3")
        cls.landing_rail = load("c12_stone_landing_rail")
        cls.hill = load("c12_stone_stair_hill_assembly")

    def tearDown(self):
        s3d.empty_scene()

    def test_twenty_exact_risers_and_goings_reach_three_metres(self):
        table = self.stair.tread_table()
        self.assertEqual(len(table), 20)
        for index, row in enumerate(table, 1):
            self.assertEqual(row["index"], index)
            self.assertEqual(row["width_mm"], 3000)
            self.assertEqual(row["going_mm"], 300)
            self.assertEqual(row["riser_mm"], 150)
            self.assertEqual(row["y0_mm"], -3000 + (index - 1) * 300)
            self.assertEqual(row["y1_mm"], -3000 + index * 300)
            self.assertEqual(row["top_mm"], index * 150)
        self.assertEqual(table[-1]["y1_mm"] - table[0]["y0_mm"], 6000)
        self.assertEqual(table[-1]["top_mm"], 3000)

    def test_each_visible_tread_is_a_separate_matching_mesh(self):
        s3d.empty_scene()
        self.stair.build()
        treads = [ob for ob in bpy.context.scene.objects
                  if ob.type == "MESH" and ob.name.startswith("tread_")]
        self.assertEqual(len(treads), 20)
        for index, ob in enumerate(sorted(treads, key=lambda o: o.name), 1):
            self.assertAlmostEqual(s3d.bbox(ob, "+Z").origin[2], index * 150, places=4)
            self.assertAlmostEqual(s3d.bbox(ob, "+Y").origin[1], -3000 + index * 300, places=4)

    def test_top_bottom_sockets_and_end_pad_share_circulation_datums(self):
        self.assertEqual(self.stair.BOTTOM_SOCKET["position_mm"], (0, -3000, 0))
        self.assertEqual(self.stair.TOP_SOCKET["position_mm"], (0, 3000, 3000))
        self.assertEqual(self.stair.TOP_SOCKET["yaw"], 6)
        self.assertEqual(self.pad.STAIR_END_TOP_MM, 150)
        self.assertEqual(self.pad.GROUND_END_TOP_MM, 0)
        self.assertEqual(self.landing.WALKING_SURFACE_MM, 600)

    def test_rails_stay_outside_clear_width_and_meet_landing_height(self):
        self.assertGreaterEqual(self.rail.INNER_FACE_X_MM, 1520)
        self.assertEqual(self.rail.height_at(-3000), 1000)
        self.assertEqual(self.rail.height_at(3000), 4000)
        self.assertEqual(self.landing_rail.TOP_RAIL_ABOVE_WALKING_MM, 1000)
        self.assertEqual(self.rail.height_at(3000) - 3000,
                         self.landing_rail.TOP_RAIL_ABOVE_WALKING_MM)

    def test_footings_stack_by_exact_height(self):
        self.assertEqual(self.footing.HEIGHT_MM, 600)
        self.assertEqual(self.footing.BOTTOM_SOCKET["up_mm"], 0)
        self.assertEqual(self.footing.TOP_SOCKET["up_mm"], 600)
        self.assertEqual(self.footing.TOP_SOCKET["position_mm"],
                         self.footing.BOTTOM_SOCKET["position_mm"])

    def test_switchback_has_two_flights_three_metres_each_and_supported_landings(self):
        placements = self.hill.placements()
        flights = [p for p in placements if p["id"] == "c12_stone_stair_3x6"]
        self.assertEqual(len(flights), 2)
        self.assertEqual([p["position_mm"][2] for p in flights], [0, 3000])
        self.assertEqual([p["yaw"] for p in flights], [0, 6])
        self.assertEqual(self.hill.TOP_CIRCULATION_HEIGHT_MM, 6000)
        for support in self.hill.support_intervals():
            self.assertLessEqual(support["bottom_mm"], support["top_mm"])
            self.assertGreater(support["top_mm"], support["bottom_mm"])

    def test_recipe_is_exact_and_queue_fragment_is_an_array(self):
        recipe_path = ROOT / "sand3d" / "recipes" / "beach-stairs" / "stairRecipes.json"
        recipe = json.loads(recipe_path.read_text())
        assembly = next(a for a in recipe["assemblies"] if a["id"] == "stone_beach_switchback_6m")
        self.assertEqual(assembly["rise_mm"], 6000)
        fragment = json.loads((ROOT / "sand3d" / "queue_fragments" / "WO-C12-015.json").read_text())
        self.assertIsInstance(fragment, list)
        self.assertIn("c12_stone_stair_3x6", {e["id"] for e in fragment})


if __name__ == "__main__":
    unittest.main(verbosity=2)
