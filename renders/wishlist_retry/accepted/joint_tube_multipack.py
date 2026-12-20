"""Five-slot `plastic` (#383c42) travel tube rack seated at z=0 holding color-coded `plastic` (#48e892) pop-top doob tubes."""
import sand3d as s3d

DARK = ("plastic", "#383C42")
GREEN = ("plastic", "#48E892")
CAP = ("plastic", "#F2F2EE")


def build():
    rack = s3d.at(s3d.material(s3d.box("tube_rack_base", 98, 38, 12), *DARK), z=0)
    parts = [rack]
    with s3d.facets(8):
        for i in range(5):
            x = -36 + i * 18
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"doob_tube_{i}", 14, 92), *GREEN), x=x, z=12))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"doob_cap_{i}", 16, 10), *CAP), x=x, z=104))
    return s3d.assembly("joint_tube_multipack", *parts)
