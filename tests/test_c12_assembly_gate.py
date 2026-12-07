"""Focused WO-C12-010 tests; deterministic and stdlib-only."""
import copy
import importlib.util
import json
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "sand3d" / "fixtures" / "urban"
SPEC = importlib.util.spec_from_file_location("c12_assembly_gate", ROOT / "sand3d" / "c12_assembly_gate.py")
gate = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = gate
SPEC.loader.exec_module(gate)


def load(name):
    return json.loads((FIXTURES / name).read_text())


def codes(result):
    return {error["code"] for error in result["errors"]}


class AssemblyGateTests(unittest.TestCase):
    def test_fixture_matrix(self):
        paths = sorted(path for path in FIXTURES.glob("*.json") if path.name != "catalog.json")
        self.assertEqual(17, len(paths))
        positives = negatives = 0
        for path in paths:
            with self.subTest(fixture=path.name):
                result, matched, _expectation = gate.fixture_verdict(path)
                self.assertTrue(matched, result["errors"])
                expect = json.loads(path.read_text())["expect"]
                positives += bool(expect["ok"])
                negatives += not expect["ok"]
                self.assertEqual(expect["ok"], result["ok"])
        self.assertEqual((7, 10), (positives, negatives))

    def test_exact_surd_sign_and_rectangle_rotation(self):
        self.assertEqual(1, gate.Ex(2, -1).sign())       # 2 - sqrt(3)
        self.assertEqual(-1, gate.Ex(1, -1).sign())      # 1 - sqrt(3)
        self.assertEqual(-1, gate.Ex(-2, 1).sign())      # -2 + sqrt(3)
        self.assertEqual(1, gate.Ex(-1, 1).sign())       # -1 + sqrt(3)
        self.assertEqual(0, gate.Ex(0, 0, 7).sign())
        self.assertNotEqual(0, gate.Ex(3, -1, 1).sign())  # (3 - sqrt(3))/2
        x, z = gate.rotate_exact_xz((gate.Ex(3000, 0), gate.Ex(0, 0)), 1)
        self.assertEqual(gate.Ex(0, 1500), x)
        self.assertEqual(gate.Ex(1500, 0), z)
        x, z = gate.rotate_exact_xz((gate.Ex(0, 0), gate.Ex(9000, 0)), 1)
        self.assertEqual(gate.Ex(-4500, 0), x)
        self.assertEqual(gate.Ex(0, 4500), z)

    def test_triangle_ring_closes_with_opposed_exact_sockets(self):
        recipe = load("valid_triangle_ring.json")
        validator = gate.AssemblyValidator(recipe, FIXTURES)
        definitions = validator.load_catalog()
        validator.parse_instances(definitions)
        self.assertEqual([], validator.errors)
        center_x, center_z = gate.EX0, gate.EX0
        for instance in validator.instances.values():
            center_x = center_x + instance.translation[0]
            center_z = center_z + instance.translation[2]
        self.assertEqual((gate.EX0, gate.EX0), (center_x, center_z))
        self.assertEqual(6, len(recipe["connections"]))
        for index, connection in enumerate(recipe["connections"]):
            a = validator.socket(connection["a"], f"a{index}")
            b = validator.socket(connection["b"], f"b{index}")
            self.assertEqual(a["point"], b["point"])
            self.assertEqual(6, (a["yaw"] - b["yaw"]) % 12)

    def test_shipped_glb_position_mismatch_is_direct(self):
        result = gate.validate_file(FIXTURES / "invalid_geometry_interface.json")
        self.assertIn("GEOMETRY_INTERFACE_MISMATCH", codes(result))
        message = next(error["message"] for error in result["errors"]
                       if error["code"] == "GEOMETRY_INTERFACE_MISMATCH")
        self.assertIn("shipped POSITION delta mm", message)
        self.assertIn("0.100", message)

    def test_c12_pose_cannot_smuggle_in_so3(self):
        recipe = copy.deepcopy(load("valid_square.json"))
        recipe["instances"][0]["pose"] = {
            "translation_mm": [0, 0, 0], "rotation_quat_xyzw": [0, 0, 0, 1],
        }
        result = gate.validate_recipe(recipe, FIXTURES)
        self.assertIn("C12_YAW", codes(result))
        self.assertIn("C12_POSE_NOT_EXACT", codes(result))

    def test_hybrid_requires_unit_quaternion(self):
        recipe = copy.deepcopy(load("valid_hybrid_dock.json"))
        recipe["instances"][1]["pose"]["rotation_quat_xyzw"] = [0, 0, 0, 2]
        result = gate.validate_recipe(recipe, FIXTURES)
        self.assertIn("SO3_QUATERNION", codes(result))

    def test_numeric_sat_handles_arbitrary_rotation_and_touching(self):
        footprint = [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)]
        local = [(x, y, z) for y in (-1.0, 1.0) for x, z in footprint]
        quaternion = (0.2, -0.3, 0.4, math.sqrt(0.75))
        rotated = [gate._quat_rotate(point, quaternion) for point in local]
        near = [gate._vadd(point, (0.5, -0.25, 0.75)) for point in rotated]
        far = [gate._vadd(point, (5.0, 0.0, 0.0)) for point in rotated]
        self.assertTrue(gate.numeric_prisms_overlap(rotated, 4, near, 4))
        self.assertFalse(gate.numeric_prisms_overlap(rotated, 4, far, 4))

    def test_vertical_failures_name_height_and_aperture(self):
        elevator = gate.validate_file(FIXTURES / "invalid_elevator_between_floors.json")
        self.assertTrue({"LANDING_HEIGHT", "SOCKET_MISMATCH"} <= codes(elevator))
        stair = gate.validate_file(FIXTURES / "invalid_stair_capped.json")
        self.assertEqual({"APERTURE_BLOCKED"}, codes(stair))
        sealed = gate.validate_file(FIXTURES / "invalid_sealed_door.json")
        self.assertEqual({"APERTURE_BLOCKED"}, codes(sealed))

    def test_functional_joint_must_belong_to_named_instance(self):
        recipe = copy.deepcopy(load("valid_door.json"))
        recipe["circulation_links"][0]["joint"]["name"] = "missing_hinge"
        result = gate.validate_recipe(recipe, FIXTURES)
        self.assertIn("JOINT_UNKNOWN", codes(result))


if __name__ == "__main__":
    unittest.main()
