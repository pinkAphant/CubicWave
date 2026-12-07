"""Composed straight/T/finger marina with an exact shore root and 17 degree SO(3) run.

This is an assembly proof, not a queue registered monolithic dock. Water modules
are bounded four-pile bays. The shore root and gangway remain unrotated.
"""
import sand3d as s3d
from dock_shore_root import build as shore
from dock_gangway_1500x3000 import build as gangway
from dock_end_3x3 import build as end_bay
from dock_finger_3x6 import build as finger
from dock_t_junction_6x3 import build as t_junction
from dock_cleat import build as cleat
from dock_ladder import build as ladder

WATER_YAW_DEG = 17.0
BED_Z = -2000


def _placed(obj, x=0, y=0, z=0, rz=0):
    s3d.at(obj, x=x, y=y, z=z, rz=rz)
    return obj


def build():
    root = shore()
    ramp = _placed(gangway(), y=3000)
    landing = _placed(end_bay(), y=6000, z=BED_Z)

    # Local origin is the pinned water-layout boundary at the landing's outer edge.
    water_parts = [
        _placed(end_bay(), y=1500, z=BED_Z),
        _placed(t_junction(), y=4500, z=BED_Z),
        _placed(finger(), x=-6000, y=4500, z=BED_Z, rz=90),
        _placed(finger(), x=6000, y=4500, z=BED_Z, rz=90),
    ]
    water = s3d.assembly("dock_so3_water_run_17deg", *water_parts)
    s3d.at(water, rz=WATER_YAW_DEG)
    s3d.transform(water, y=7500)

    fittings = [
        _placed(cleat(), x=-1100, y=5300, z=800),
        _placed(cleat(), x=1100, y=6700, z=800),
        _placed(ladder(), x=1450, y=6000, z=-1600),
    ]
    return s3d.assembly("dock_marina_assembly", root, ramp, landing, water, *fittings)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dock_marina_assembly.glb")
