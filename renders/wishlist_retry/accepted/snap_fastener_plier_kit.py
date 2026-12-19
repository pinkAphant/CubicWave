"""Metal snap-fastener plier press with rubberized handles and snap-cap tray."""
import sand3d as s3d

BLUE = ("painted_metal", "#3888C4")
CHROME = ("chrome", "#D4DAE0")
CAP_RED = ("plastic", "#E03838")
CAP_BLUE = ("plastic", "#3868C8")
CAP_GREEN = ("plastic", "#38A858")


def build():
    parts = []
    # Compact plier press seated at z=0 (158 x 92 x 26 mm)
    for sy, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.at(s3d.material(s3d.box(f"plier_handle_{tag}", 118, 14, 14), *BLUE), x=-18, y=sy * 16, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"plier_jaw_{tag}", 42, 14, 22), *CHROME), x=60, y=sy * 9, z=2))
    parts.append(s3d.at(s3d.material(s3d.box("plier_hinge", 20, 26, 26), *CHROME), x=28, y=0, z=0))

    # Tiny compartment tray of colorful snap caps (92 x 92 mm)
    parts.append(s3d.at(s3d.material(s3d.box("cap_tray", 92, 92, 10), *CHROME), x=112, y=-32, z=0))
    with s3d.facets(6):
        for i, mat in enumerate((CAP_RED, CAP_BLUE, CAP_GREEN)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"snap_cap_{i}", 20, 12), *mat), x=88 + i * 24, y=-52, z=10))
    return s3d.assembly("snap_fastener_plier_kit", *parts)
