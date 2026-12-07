"""Focused WO-C12-013 source tests; run with .venv-sand3d/bin/python."""
import importlib.util
import math
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "sand3d"))

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

import sand3d as s3d
from export_khr import _bbox, _geom, _rebase, _triangles
from sand3d import _core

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


class IglooSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.common = load("c12_igloo_common")
        cls.shell = load("c12_igloo_shell_9m")
        cls.door = load("c12_igloo_door")
        cls.tunnel = load("c12_igloo_tunnel")
        cls.furniture = load("c12_igloo_furniture")
        cls.storage = load("c12_igloo_storage_dome")

    def tearDown(self):
        s3d.empty_scene()

    def test_base_has_exact_twelve_sector_lattice_and_shared_seams(self):
        points = self.common.ring_points(5000)
        self.assertEqual(len(points), 12)
        for x, y in points:
            candidates = {0.0, 2500.0, 5000.0, 2500 * math.sqrt(3)}
            self.assertTrue(any(math.isclose(abs(x), v, abs_tol=1e-8) for v in candidates), (x, y))
            self.assertTrue(any(math.isclose(abs(y), v, abs_tol=1e-8) for v in candidates), (x, y))
            self.assertTrue(math.isclose(math.hypot(x, y), 5000, abs_tol=1e-8))
        for sector in range(12):
            a = self.common.sector_profile(5000, 4500, sector)
            b = self.common.sector_profile(5000, 4500, (sector + 1) % 12)
            self.assertEqual(a[1], b[0])
            self.assertEqual(a[2], b[3])

    def test_courses_stack_without_gaps_and_keep_nine_metre_clear_base(self):
        self.assertEqual(self.shell.INTERIOR_DIAMETER_MM, 9000)
        self.assertEqual(len(self.shell.COURSES), 12)
        previous = None
        for course in self.shell.COURSES:
            bottom, top, outer0, outer1, inner0, inner1 = course
            self.assertEqual((top - bottom) % 1, 0)
            self.assertGreater(outer0, inner0)
            self.assertGreater(outer1, inner1)
            self.assertGreaterEqual(outer0, outer1)
            if previous:
                self.assertEqual(bottom, previous[1])
                self.assertEqual(outer0, previous[3])
                self.assertEqual(inner0, previous[5])
            previous = course
        self.assertEqual(self.shell.COURSES[0][4] * 2, 9000)
        self.assertEqual(self.shell.COURSES[-1][1] + self.shell.CROWN_THICKNESS_MM, 5700)

    def test_shell_entry_and_vent_are_real_apertures_crown_elsewhere_closed(self):
        s3d.empty_scene()
        self.shell.build()
        tree = scene_bvh()
        theta = math.radians(self.shell.ENTRY_ANGLE_DEG)
        radial = Vector((math.cos(theta), math.sin(theta), 0))
        origin = radial * 7000 + Vector((0, 0, 1200))
        hit = tree.ray_cast(origin, -radial, 8000)
        self.assertIsNone(hit[0], "standing-height entry ray must cross the shell")
        crown_hit = tree.ray_cast(Vector((900, 0, 7000)), Vector((0, 0, -1)), 8000)
        self.assertIsNotNone(crown_hit[0], "crown must be closed away from its vent")
        vent_hit = tree.ray_cast(Vector((0, 0, 7000)), Vector((0, 0, -1)), 8000)
        self.assertIsNone(vent_hit[0], "declared crown vent must be open")

    def test_shell_export_normals_survive_exact_rebasing(self):
        s3d.empty_scene()
        self.shell.build()
        bpy.context.view_layer.update()
        failures = []
        for ob in bpy.context.scene.objects:
            if ob.type != "MESH":
                continue
            tris = _triangles(ob, _core.world(ob))
            if not tris:
                continue
            lo, hi = _bbox(tris)
            centre = tuple(round((lo[k] + hi[k]) / 2.0, 6) for k in range(3))
            geom = _geom(_rebase(tris, centre))
            zero = [i for i in range(len(geom["idx"]) // 3)
                    if geom["nrm"][3 * i] == (0.0, 0.0, 0.0)]
            if zero:
                failures.append((ob.name, zero))
        self.assertEqual(failures, [], "exported triangles must not acquire zero normals")

    def test_inner_door_and_tunnel_are_standing_usable(self):
        self.assertGreaterEqual(self.tunnel.CLEAR_WIDTH_MM, 1800)
        self.assertGreaterEqual(self.tunnel.CLEAR_HEIGHT_MM, 2200)
        self.assertEqual(self.door.HINGE_RANGE, (0, 95))
        self.assertLessEqual(self.door.LEAF_WIDTH_MM, self.tunnel.CLEAR_WIDTH_MM)
        s3d.empty_scene()
        self.door.build()
        jointed = [ob for ob in bpy.context.scene.objects if ob.get("s3d~joints")]
        self.assertEqual(len(jointed), 1)

    def test_furniture_leaves_entry_corridor_clear_and_storage_is_open(self):
        self.assertGreaterEqual(self.furniture.SLEEPING_PLATFORM_TOP_MM, 400)
        self.assertTrue(self.furniture.NICHE_OPEN_FRONT)
        for bounds in self.furniture.ENTRY_KEEP_OUT_BOUNDS:
            self.assertFalse(self.furniture.overlaps_entry(bounds))

    def test_storage_variant_reuses_course_language(self):
        self.assertEqual(self.storage.SECTORS, 12)
        self.assertGreaterEqual(self.storage.CLEAR_HEIGHT_MM, 2100)
        self.assertTrue(self.storage.HAS_OPEN_ENTRY)
        s3d.empty_scene()
        self.storage.build()
        tree = scene_bvh()
        theta = math.radians(300)
        radial = Vector((math.cos(theta), math.sin(theta), 0))
        hit = tree.ray_cast(radial * 4000 + Vector((0, 0, 1050)), -radial, 5000)
        self.assertIsNone(hit[0], "storage dome entry must be cut at its own smaller radius")


if __name__ == "__main__":
    unittest.main(verbosity=2)
