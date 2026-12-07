"""Source-level regression contracts for the C12 support and drawbridge fixes.

Run from the repository root with the Sand3D Python environment:
  PYTHONDONTWRITEBYTECODE=1 .venv-sand3d/bin/python \
    delivery/bridge-core/assembly_contract_test.py
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import sys
import unittest

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "sand3d" / "programs"))

import c12_bridge_common as bridge_common  # noqa: E402
import c12_drawbridge_leaf_3x6 as drawbridge_leaf  # noqa: E402


def recipe(name: str):
    return json.loads((ROOT / "sand3d" / "recipes" / "bridge" / name).read_text())


def queue_entry(queue_path: str, asset: str):
    rows = json.loads((ROOT / queue_path).read_text())
    return next(row for row in rows if row["id"] == asset)


def assembly_objects(root):
    result = []
    pending = list(root.children)
    while pending:
        ob = pending.pop()
        result.append(ob)
        pending.extend(ob.children)
    return result


def mesh_bounds_mm(root):
    points = [
        ob.matrix_world @ Vector(corner)
        for ob in assembly_objects(root)
        if ob.type == "MESH"
        for corner in ob.bound_box
    ]
    lo = [round(min(point[i] for point in points), 3) for i in range(3)]
    hi = [round(max(point[i] for point in points), 3) for i in range(3)]
    return lo, hi


def object_bounds_mm(name: str):
    ob = bpy.data.objects[name]
    points = [ob.matrix_world @ Vector(corner) for corner in ob.bound_box]
    lo = [round(min(point[i] for point in points), 3) for i in range(3)]
    hi = [round(max(point[i] for point in points), 3) for i in range(3)]
    return lo, hi


class SupportStackContract(unittest.TestCase):
    def assert_support_stack(self, cap_up, pier_ups, bearing_ups):
        cap_bottom, cap_top = cap_up, cap_up + 600
        bearing_ranges = [(up, up + 200) for up in bearing_ups]
        pier_ranges = [(up, up + 3000) for up in pier_ups]

        self.assertEqual(bearing_ranges, [(-200, 0), (-200, 0)])
        self.assertEqual(cap_top, -200)
        overlap = max(0, max(min(cap_top, top) - max(cap_bottom, bottom) for bottom, top in bearing_ranges))
        visible = min(top - max(bottom, cap_top) for bottom, top in bearing_ranges)
        self.assertEqual(overlap, 0)
        self.assertEqual(visible, 200)
        self.assertEqual(pier_ranges, [(-3800, -800), (-6800, -3800)])
        self.assertEqual(pier_ranges[0][1], cap_bottom)
        self.assertEqual(pier_ranges[1][1], pier_ranges[0][0])
        self.assertEqual(pier_ranges[-1][0], -6800)

    def test_bridge_core_support_stack_has_exact_contacts(self):
        support = recipe("bridgeCore.json")["supportStack"]
        self.assert_support_stack(
            support["cap"]["positionMm"][1],
            [row["positionMm"][1] for row in support["pierCourses"]],
            [row["positionMm"][1] for row in support["bearings"]],
        )

    def test_river_support_stack_has_exact_contacts(self):
        rows = recipe("riverCrossing.json")["repeatPerSupport"]
        by_asset = {}
        for row in rows:
            by_asset.setdefault(row["asset"], []).append(row["positionMm"][1])
        self.assert_support_stack(
            by_asset["c12_bridge_pile_cap_6x3"][0],
            by_asset["c12_bridge_pier_3x3"],
            by_asset["c12_bridge_bearing_750"],
        )

    def test_bounded_module_dimensions_match_both_queues(self):
        expected = {
            "c12_bridge_pier_3x3": [1600, 1600, 3000],
            "c12_bridge_pile_cap_6x3": [6000, 3000, 600],
            "c12_bridge_bearing_750": [750, 750, 200],
            "c12_drawbridge_leaf_3x6": [4750, 7000, 6000],
            "c12_bridge_pylon_brace_6x3": [6000, 3000, 3000],
        }
        fragments = {
            "c12_bridge_pier_3x3": "sand3d/queue_fragments/WO-C12-017.json",
            "c12_bridge_pile_cap_6x3": "sand3d/queue_fragments/WO-C12-017.json",
            "c12_bridge_bearing_750": "sand3d/queue_fragments/WO-C12-017.json",
            "c12_drawbridge_leaf_3x6": "sand3d/queue_fragments/WO-C12-019.json",
            "c12_bridge_pylon_brace_6x3": "sand3d/queue_fragments/WO-C12-017.json",
        }
        for asset, dims in expected.items():
            with self.subTest(asset=asset):
                self.assertEqual(queue_entry("sand3d/queue.json", asset)["dims_mm"], dims)
                self.assertEqual(queue_entry(fragments[asset], asset)["dims_mm"], dims)


class DrawbridgeSourceContract(unittest.TestCase):
    def setUp(self):
        bpy.ops.wm.read_factory_settings(use_empty=True)

    def test_leaf_has_road_datum_hinge_and_overhead_side_counterweights(self):
        root = drawbridge_leaf.build().root
        bpy.context.view_layer.update()
        self.assertEqual(mesh_bounds_mm(root), ([-2375, -3500, 0], [2375, 3500, 6000]))

        body = bpy.data.objects["bascule_leaf_body"]
        joints = json.loads(body["s3d~joints"])
        hinge = next(row for row in joints if row["name"] == "drawbridge_leaf_hinge")
        world_pivot = root.matrix_world @ Vector((0, hinge["pivot"][7], hinge["pivot"][11]))
        self.assertEqual([round(world_pivot.y, 3), round(world_pivot.z, 3)], [-2500, 400])
        crossing = recipe("drawbridgeCrossing.json")
        for mechanism in crossing["mechanisms"]:
            if mechanism["asset"] == "c12_drawbridge_leaf_3x6":
                self.assertEqual(mechanism["positionMm"][1], 0)
        self.assertEqual(crossing["fixedSpanCentresMm"], [-15000, -9010, 9010, 15000])
        self.assertEqual(crossing.get("innerFixedFenceCentreXmm"), [-2500, 2500])
        self.assertEqual(min(abs(x) for x in crossing.get("innerFixedFenceCentreXmm", [0, 0])) - 75 - 2375, 50)
        slab_lo, slab_hi = object_bounds_mm("bridge_slab")
        self.assertEqual([slab_lo[2], slab_hi[2]], [10, 300])
        walk_lo, walk_hi = object_bounds_mm("sidewalk_walk_surface")
        self.assertEqual([walk_lo[2], walk_hi[2]], [10, 400])
        for side in ("left", "right"):
            stringer_lo, stringer_hi = object_bounds_mm(f"deck_stringer_{side}")
            self.assertEqual([stringer_lo[2], stringer_hi[2]], [10, 300])

        for side, sx in (("left", -1), ("right", 1)):
            self.assertEqual(
                object_bounds_mm(f"counterweight_{side}"),
                ([sx * 2050 - 250, -3500, 4400], [sx * 2050 + 250, -2500, 6000]),
            )
            mast_lo, mast_hi = object_bounds_mm(f"counterweight_mast_{side}")
            self.assertEqual([mast_lo[1], mast_lo[2], mast_hi[1], mast_hi[2]], [-2500, 400, -2300, 4400])
            self.assertGreater(min(abs(mast_lo[0]), abs(mast_hi[0])), 2250)
            self.assertLessEqual(max(abs(mast_lo[0]), abs(mast_hi[0])), 2375)

        rear_bottom_clearance = 400 - 1000 * math.sin(math.radians(75)) + 4000 * math.cos(math.radians(75))
        self.assertAlmostEqual(rear_bottom_clearance, 469.350354, places=5)

    def test_pylon_bracing_stays_on_outer_side_planes(self):
        root = bridge_common.pylon_brace().root
        bpy.context.view_layer.update()
        self.assertEqual(mesh_bounds_mm(root), ([-3000, -1500, 0], [3000, 1500, 3000]))
        for ob in assembly_objects(root):
            if ob.type == "MESH" and (ob.name.startswith("cross_brace") or ob.name.startswith("side_beam")):
                points = [ob.matrix_world @ Vector(corner) for corner in ob.bound_box]
                inner_x = min(abs(point.x) for point in points)
                self.assertGreater(inner_x, 2375, ob.name)
        for ob in assembly_objects(root):
            if ob.type != "MESH":
                continue
            for corner in ob.bound_box:
                point = ob.matrix_world @ Vector(corner)
                if abs(point.z) < 0.001:
                    self.assertAlmostEqual(point.x, round(point.x), places=3, msg=ob.name)
                    self.assertAlmostEqual(point.y, round(point.y), places=3, msg=ob.name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
