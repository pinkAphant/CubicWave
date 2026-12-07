"""Hook Cane (1H) — classic walnut walking cane with curved J-hook crook and brass ferrule ported from threejs-khr-melee, ~1060 mm tall, seated at z=0."""
import math
import sand3d as s3d

WALNUT = ("walnut", "#503527")
DARK_STEEL = ("steel", "#3F4B59")
BRASS = ("brass", "#D6A84A")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    # Parameters in mm (from MELEE_PRESETS['cane'])
    grip_len = 150.0
    grip_r = 18.0
    blade_len = 820.0
    hook_r = 75.0

    with s3d.facets(12):
        # Rubber tip ferrule seated at z=0
        ferrule = s3d.material(
            s3d.cone("cane_rubber_ferrule", grip_r * 1.84, 16.0, d2=grip_r * 2.14),
            *RUBBER,
        )
        parts.append(s3d.at(ferrule, z=0.0))

        # Lower grip section
        z_grip = 14.0
        grip = s3d.material(
            s3d.cone("grip_core", grip_r * 2.12, grip_len, d2=grip_r * 2.0),
            *WALNUT,
        )
        parts.append(s3d.at(grip, z=z_grip))

        # Brass collar ring between lower shaft and crook shaft
        z_base = z_grip + grip_len
        collar = s3d.material(
            s3d.cone("cane_brass_collar", grip_r * 2.24, 16.0, d2=grip_r * 2.08),
            *BRASS,
        )
        parts.append(s3d.at(collar, z=z_base - 4.0))

        # Swept walnut shaft curving into a 1.18*pi J-hook crook
        pts = [
            (0.0, 0.0, z_base),
            (0.0, 0.0, z_base + blade_len * 0.42),
            (0.0, 0.0, z_base + blade_len * 0.82),
        ]
        for i in range(1, 10):
            ang = (i / 9.0) * math.pi * 1.18
            cz = z_base + blade_len * 0.82 + math.sin(ang) * hook_r + 20.0
            cy = hook_r - math.cos(ang) * hook_r
            pts.append((0.0, cy, cz))

        path = s3d.spline(pts)
        shaft_hook = s3d.material(
            s3d.sweep("cane_shaft_and_hook", s3d.circle(grip_r * 1.6), path),
            *WALNUT,
        )
        parts.append(shaft_hook)

    asm = s3d.assembly("melee_cane", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
