"""Focused source-level acceptance tests for WO-C12-011.

These tests exercise the exact recipes and a small real-geometry smoke build. They
intentionally do not run the shared build gate or touch its outputs.
"""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROGRAMS = ROOT / "sand3d" / "programs"
# Resolve the actual Sand3D API, not the repository's sand3d/ namespace directory.
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(PROGRAMS))

from c12_rci_spec import (  # noqa: E402
    EXPECTED_SHAPES,
    expanded_recipe,
    load_all_recipes,
    rectangles_overlap,
)


def _load_program(name):
    spec = importlib.util.spec_from_file_location(name, PROGRAMS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _all_walls(recipe):
    yield from recipe["exterior"].values()
    yield from recipe["partitions"]


def _openings(recipe):
    for wall in _all_walls(recipe):
        for opening in wall["openings"]:
            yield wall, opening


class RecipeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = load_all_recipes()
        cls.recipes = {
            (zone, shape["id"], variant): expanded_recipe(zone, shape["id"], variant)
            for zone, data in cls.raw.items()
            for shape in data["shapes"]
            for variant in ("light", "medium", "dense")
        }

    def test_required_shape_coverage(self):
        self.assertEqual(
            EXPECTED_SHAPES,
            {zone: tuple(shape["id"] for shape in data["shapes"])
             for zone, data in self.raw.items()},
        )

    def test_variants_change_plan_and_height(self):
        for zone, shape_id, _variant in self.recipes:
            variants = [self.recipes[(zone, shape_id, v)]
                        for v in ("light", "medium", "dense")]
            heights = {r["storey_height_mm"] for r in variants}
            plans = {(r["storeys"], tuple(p["id"] for p in r["partitions"]))
                     for r in variants}
            self.assertGreater(len(heights), 1, f"{shape_id}: color-only variant")
            self.assertGreater(len(plans), 1, f"{shape_id}: identical plans")

    def test_every_personnel_door_has_real_articulated_leaf(self):
        for key, recipe in self.recipes.items():
            roles = set()
            for wall, opening in _openings(recipe):
                if opening["kind"] not in ("door", "rollup"):
                    continue
                roles.add(opening.get("access"))
                self.assertGreaterEqual(opening["width_mm"], 900, key)
                self.assertGreaterEqual(opening["height_mm"], 2100, key)
                self.assertIn("leaf", opening, f"{key}: fake door {opening['id']}")
                self.assertIn(opening["leaf"]["kind"], ("revolute", "prismatic"))
                self.assertGreater(opening["leaf"]["range_mm_or_deg"][1], 0)
                self.assertGreaterEqual(opening["width_mm"], 900)
                self.assertGreaterEqual(opening["height_mm"], 2100)
                self.assertIn("keep_clear_mm", opening)
            self.assertIn("front", roles, f"{key}: no front access")
            self.assertTrue({"rear", "service"} & roles, f"{key}: no rear/service access")

    def test_windows_are_apertures_not_facade_decals(self):
        for key, recipe in self.recipes.items():
            windows = [o for _w, o in _openings(recipe) if o["kind"] == "window"]
            self.assertTrue(windows, f"{key}: no real window aperture")
            for opening in windows:
                self.assertGreaterEqual(opening["width_mm"], 600)
                self.assertGreaterEqual(opening["height_mm"], 600)
                self.assertGreaterEqual(opening["sill_mm"], 0)
                self.assertLess(opening["sill_mm"] + opening["height_mm"],
                                recipe["wall_height_mm"])

    def test_stairs_reach_matching_uncapped_landings(self):
        for key, recipe in self.recipes.items():
            for stair in recipe["stairs"]:
                self.assertEqual(stair["risers"] * stair["rise_mm"],
                                 recipe["storey_height_mm"], key)
                self.assertGreaterEqual(stair["width_mm"], 900)
                self.assertGreaterEqual(stair["going_mm"], 240)
                self.assertLessEqual(stair["rise_mm"], 200)
                openings = [o for o in recipe["floor_openings"]
                            if o["floor"] == stair["target_floor"]
                            and o["kind"] == "stair"]
                self.assertEqual(len(openings), 1, f"{key}: missing stair aperture")
                opening = openings[0]
                self.assertFalse(opening["capped"])
                sx0, sy0, sx1, sy1 = stair["rect_mm"]
                ox0, oy0, ox1, oy1 = opening["rect_mm"]
                self.assertTrue(ox0 <= sx0 and oy0 <= sy0 and ox1 >= sx1 and oy1 >= sy1,
                                f"{key}: capped or undersized stair opening")
                lx0, ly0, lx1, ly1 = stair["landing_rect_mm"]
                self.assertGreaterEqual(min(lx1 - lx0, ly1 - ly0), 900)
                self.assertTrue(ox0 <= lx0 and oy0 <= ly0 and ox1 >= lx1 and oy1 >= ly1)

    def test_stairs_and_landings_stay_inside_plan(self):
        for key, recipe in self.recipes.items():
            w, d = recipe["size_mm"]
            for stair in recipe["stairs"]:
                for rect_name in ("rect_mm", "landing_rect_mm"):
                    x0, y0, x1, y1 = stair[rect_name]
                    self.assertGreaterEqual(x0, -w / 2, f"{key}: stair escapes -X")
                    self.assertGreaterEqual(y0, -d / 2, f"{key}: stair escapes -Y")
                    self.assertLessEqual(x1, w / 2, f"{key}: stair escapes +X")
                    self.assertLessEqual(y1, d / 2, f"{key}: stair escapes +Y")

    def test_furniture_preserves_door_swings_and_routes(self):
        for key, recipe in self.recipes.items():
            for wall, opening in _openings(recipe):
                if "keep_clear_mm" not in opening:
                    continue
                opening_floor = wall.get("floor", 0)
                for furniture in recipe["furniture"]:
                    if furniture["floor"] != opening_floor:
                        continue
                    self.assertFalse(rectangles_overlap(opening["keep_clear_mm"], furniture["rect_mm"]),
                                     f"{key}: {furniture['id']} blocks {opening['id']}")
            for route in recipe["pedestrian_routes"]:
                self.assertGreaterEqual(route["clear_width_mm"], 900)
                for furniture in recipe["furniture"]:
                    if furniture["floor"] != route["floor"]:
                        continue
                    self.assertFalse(rectangles_overlap(route["rect_mm"], furniture["rect_mm"]),
                                     f"{key}: {furniture['id']} seals {route['id']}")

    def test_furniture_stays_inside_the_declared_plan(self):
        for key, recipe in self.recipes.items():
            w, d = recipe["size_mm"]
            for furniture in recipe["furniture"]:
                x0, y0, x1, y1 = furniture["rect_mm"]
                self.assertGreaterEqual(x0, -w / 2, f"{key}: {furniture['id']} escapes -X")
                self.assertGreaterEqual(y0, -d / 2, f"{key}: {furniture['id']} escapes -Y")
                self.assertLessEqual(x1, w / 2, f"{key}: {furniture['id']} escapes +X")
                self.assertLessEqual(y1, d / 2, f"{key}: {furniture['id']} escapes +Y")

    def test_row_house_party_walls_close_at_exact_three_metre_pitch(self):
        recipe = self.recipes[("residential", "row_house_3x6", "medium")]
        self.assertEqual(recipe["party_wall_pitch_mm"], 3000)
        left, right = recipe["party_wall_sockets_mm"]
        self.assertEqual(right[0] - left[0], 3000)
        neighbor_left = [left[0] + 3000, left[1]]
        self.assertEqual(neighbor_left, right)
        self.assertEqual(left[1], right[1])

    def test_industrial_vehicle_approaches_are_clear(self):
        for shape_id in ("workshop_9x12", "warehouse_12x18", "loading_dock_6x3"):
            for variant in ("light", "medium", "dense"):
                recipe = self.recipes[("industrial", shape_id, variant)]
                self.assertTrue(recipe["vehicle_routes"])
                for route in recipe["vehicle_routes"]:
                    self.assertGreaterEqual(route["clear_width_mm"], 3500)
                    self.assertGreaterEqual(route["clear_height_mm"], 3000)
                    self.assertGreaterEqual(route["approach_depth_mm"], 6000)
                    for obstacle in recipe.get("route_obstacles", []):
                        self.assertFalse(rectangles_overlap(route["rect_mm"], obstacle["rect_mm"]))

    def test_expansion_is_deterministic_and_does_not_mutate_source(self):
        before = copy.deepcopy(self.raw)
        first = expanded_recipe("commercial", "diner_9x12", "dense")
        second = expanded_recipe("commercial", "diner_9x12", "dense")
        self.assertEqual(first, second)
        self.assertEqual(self.raw, before)

    def test_queue_fragment_contains_normal_entries_for_every_shape(self):
        fragment = ROOT / "sand3d" / "queue_fragments" / "WO-C12-011.json"
        entries = json.loads(fragment.read_text())
        self.assertIsInstance(entries, list)
        ids = [entry["id"] for entry in entries]
        self.assertEqual(len(ids), len(set(ids)))
        expected = {f"c12_rci_{shape_id}" for shapes in EXPECTED_SHAPES.values() for shape_id in shapes}
        self.assertTrue(expected <= {entry["id"] for entry in entries})
        for entry in entries:
            self.assertTrue(entry["id"].startswith("c12_rci_"))
            self.assertEqual(entry["id"], entry["program"])
            self.assertGreater(len(entry["dims_mm"]), 2)
            self.assertTrue(all(v > 0 for v in entry["dims_mm"]))
            self.assertGreaterEqual(entry["tri_budget"], 1000)
            self.assertIsInstance(entry["joints"], list)


class GeometrySmokeTests(unittest.TestCase):
    def test_shack_builds_real_geometry_at_declared_scale(self):
        module = _load_program("c12_rci_shack_3x6")
        obj = module.build("medium")
        import sand3d as s3d
        faces = {side: s3d.bbox(obj, side).origin
                 for side in ("-X", "+X", "-Y", "+Y", "-Z", "+Z")}
        self.assertAlmostEqual(faces["+X"][0] - faces["-X"][0], 3000, delta=2)
        self.assertAlmostEqual(faces["+Y"][1] - faces["-Y"][1], 6000, delta=2)
        self.assertAlmostEqual(faces["-Z"][2], 0, delta=0.01)
        self.assertTrue(any("front_door" in child.name for child in obj.root.children))

    def test_workshop_and_row_house_build(self):
        workshop = _load_program("c12_rci_workshop_9x12").build("medium")
        self.assertIsNotNone(workshop)
        row_house = _load_program("c12_rci_row_house_3x6").build("dense")
        import sand3d as s3d
        self.assertAlmostEqual(s3d.bbox(row_house, "+Y").origin[1] -
                               s3d.bbox(row_house, "-Y").origin[1], 6000, delta=2)

    def test_upper_partition_door_has_real_leaf_geometry(self):
        row_house = _load_program("c12_rci_row_house_3x6").build("medium")
        names = [child.name for child in row_house.root.children_recursive]
        self.assertTrue(any("landing_door_leaf" in name for name in names), names)


if __name__ == "__main__":
    unittest.main()
