"""Regression for a static group carrying a real hinged child. Run in the Sand3D environment."""
import tempfile
from pathlib import Path
import sand3d as s
from export_khr import export_piece

def test_static_group_hinge():
    s.empty_scene()
    base = s.group("frame", s.box("post", 100, 100, 2000),
                   s.at(s.box("lintel", 900, 100, 100), x=400, z=2000))
    pivot = s.local(base, 50, 0, 0)
    door = s.at(s.box("leaf", 800, 60, 1900), x=450)
    s.joint("hinge", door, pivot, kind="revolute", axis="+Z", range=(0, 90))
    with tempfile.TemporaryDirectory() as folder:
        report = export_piece(s.assembly("doorway", base, door), Path(folder)/"door.glb")
        assert len(report["joints"]) == 1

if __name__ == "__main__":
    test_static_group_hinge()
