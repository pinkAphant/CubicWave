"""Modular drawbridge pylon sheave with a live revolute bearing."""
import sand3d as s3d
from c12_bridge_common import DARK_STEEL, STEEL

PIECE_META = {"mass_kg": {"drawbridge_sheave_spin": 85.0}, "roles": {"drawbridge_sheave_spin": "drawbridge_sheave"}}


def build():
    support = s3d.material(s3d.box("sheave_support", 1500, 400, 1200), *DARK_STEEL)
    wheel = s3d.material(s3d.at(s3d.extrude("sheave_wheel", s3d.polygon(20, 1000), 240), rx=90, z=1100, anchor="center"), *STEEL)
    s3d.joint("drawbridge_sheave_spin", wheel, on=s3d.bbox(support, "+Z"), kind="revolute", axis="Y", range=(0, 90))
    return s3d.assembly("c12_drawbridge_pylon_sheave", support, wheel)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_drawbridge_pylon_sheave.glb")
