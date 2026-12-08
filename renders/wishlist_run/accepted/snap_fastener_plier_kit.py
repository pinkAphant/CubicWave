"""Metal snap-fastener plier press with rubberized handles and snap-cap tray."""
import sand3d as s3d

BLUE = ("painted_metal", "#3888C4")
CHROME = ("chrome", "#D4DAE0")
CAP_RED = ("plastic", "#D6342C")
CAP_BLUE = ("plastic", "#2A68B8")
CAP_GREEN = ("plastic", "#2E8B57")
CAP_YELLOW = ("plastic", "#E8C228")


def build():
    parts = []
    # Snap-fastener plier press seated at z=0 (158 x 92 x 26 mm)
    parts.append(s3d.at(s3d.material(s3d.box("plier_handle_1", 118, 14, 14), *BLUE), x=-20, y=-22, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("plier_handle_2", 118, 14, 14), *BLUE), x=-20, y=22, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("plier_jaw_1", 48, 16, 18), *CHROME), x=63, y=-12, z=4))
    parts.append(s3d.at(s3d.material(s3d.box("plier_jaw_2", 48, 16, 18), *CHROME), x=63, y=12, z=4))
    parts.append(s3d.at(s3d.material(s3d.box("plier_pivot", 22, 56, 26), *CHROME), x=24, y=0, z=0))

    # Tiny compartment tray of colorful snap caps (92 x 92 mm)
    parts.append(s3d.at(s3d.material(s3d.box("cap_tray", 92, 92, 10), *CHROME), x=-33, y=0, z=0))
    with s3d.facets(6):
        for i, mat in enumerate((CAP_RED, CAP_BLUE, CAP_GREEN, CAP_YELLOW)):
            cx = -60 + (i % 2) * 44
            cy = -22 + (i // 2) * 44
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"snap_cap_{i}", 22, 12), *mat), x=cx, y=cy, z=10))

    return s3d.assembly("snap_fastener_plier_kit", *parts)
