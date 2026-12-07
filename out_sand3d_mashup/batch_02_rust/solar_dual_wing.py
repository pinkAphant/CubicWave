"""Dual-wing tracking solar array on central steel pedestal 2320x1080x1620 mm."""
import sand3d as s3d

FRAME = ("aluminium", "#9CA4AC")
CELL = ("glass", "#193054")
STEEL = ("steel", "#3B4046")
BOX = ("painted_metal", "#4C5C52")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 920, 920, 100), *STEEL), z=0))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_post", 200, 1040), *STEEL), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("tracker_bar", 2100, 110, 110), *STEEL), z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_box", 280, 220, 320), *BOX), y=180, z=540))
    for sx in (-580, 580):
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_frame_{sx}", 1080, 940, 56), *FRAME), x=sx, z=1220, rx=-26))
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_cell_{sx}", 1000, 860, 20), *CELL), x=sx, z=1268, rx=-26))
    return s3d.assembly("solar_dual_wing", *parts)
