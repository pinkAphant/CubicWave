"""Full igloo assembly and recipe checks for WO-C12-013."""
import importlib.util
import json
import math
from pathlib import Path
import unittest

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import sand3d as s3d

ROOT = Path(__file__).resolve().parents[2]
PROGRAMS = ROOT / "sand3d" / "programs"


def load(name):
    spec = importlib.util.spec_from_file_location(name, PROGRAMS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def scene_bvh():
    bpy.context.view_layer.update()
    vertices, polygons = [], []
    for ob in bpy.context.scene.objects:
        if ob.type != "MESH":
            continue
        base = len(vertices)
        vertices.extend(ob.matrix_world @ v.co for v in ob.data.vertices)
        polygons.extend(tuple(base + i for i in p.vertices) for p in ob.data.polygons)
    return BVHTree.FromPolygons(vertices, polygons)


class IglooAssemblyTests(unittest.TestCase):
    def test_door_opens_the_actual_traversal_path(self):
        assembly = load("c12_igloo_9m")
        s3d.empty_scene()
        obj = assembly.build()
        theta = math.radians(assembly.ENTRY_ANGLE_DEG)
        radial = Vector((math.cos(theta), math.sin(theta), 0))
        origin = radial * 7000 + Vector((0, 0, 1100))
        closed = scene_bvh().ray_cast(origin, -radial, 8000)
        self.assertIsNotNone(closed[0], "closed timber leaf must occupy the real aperture")
        s3d.pose(obj, 95, joint="inner_door_hinge")
        opened = scene_bvh().ray_cast(origin, -radial, 8000)
        self.assertIsNone(opened[0], "95-degree open leaf must clear a standing traversal ray")

    def test_recipe_and_queue_fragment(self):
        recipe = json.loads((ROOT / "sand3d" / "recipes" / "igloo" / "iglooRecipes.json").read_text())
        main = next(a for a in recipe["assemblies"] if a["id"] == "igloo_9m")
        self.assertEqual(main["placementClass"], "c12")
        self.assertEqual(main["clearInteriorMm"], 9000)
        self.assertEqual(main["entry"]["clearHeightMm"], 2400)
        fragment = json.loads((ROOT / "sand3d" / "queue_fragments" / "WO-C12-013.json").read_text())
        self.assertIsInstance(fragment, list)
        ids = {entry["id"] for entry in fragment}
        self.assertIn("c12_igloo_9m", ids)
        self.assertIn("c12_igloo_storage_dome", ids)


if __name__ == "__main__":
    unittest.main(verbosity=2)
