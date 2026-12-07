"""Compact 5L rusted trapezoidal reserve fuel flask with wire bail handle and brass cap (230x120x285 mm)."""
import sand3d as s3d

ORANGE_RUST = ("painted_metal", "#B3562B")
BRASS = ("brass", "#C49C48")
STEEL = ("steel", "#52565A")


def build():
    parts = []
    lower = s3d.chamfer(s3d.material(s3d.box("flask_lower", 230, 120, 195), *ORANGE_RUST), 10)
    parts.append(lower)
    upper = s3d.material(s3d.wedge("flask_shoulder", 230, 120, 55, top=90), *ORANGE_RUST)
    parts.append(s3d.at(upper, z=190))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck", 38, 28), *STEEL), x=45, z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap", 44, 20), *BRASS), x=45, z=265))
        # Wire bail handle posts & crossbar
        parts.append(s3d.at(s3d.material(s3d.cylinder("bail_l", 8, 45), *STEEL), x=-65, z=235))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bail_r", 8, 45), *STEEL), x=-5, z=235))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bail_bar", 10, 68), *STEEL), x=-69, z=278, ry=90))
    asm = s3d.assembly("jerrycan_emergency_5l_flask", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
