"""Benchtop tokamak arc-reactor test stand with glowing plasma ring and copper coils."""
import math
import sand3d as s3d

ALUMINIUM = ("aluminium", "#969CA2")
COPPER = ("copper", "#C67B48")
PLASMA = ("light", "#66EEFF")
DARK_STEEL = ("steel", "#34383E")


def build():
    parts = []
    # 380 x 380 mm aluminium tripod base seated at z=0
    for i, (lx, ly) in enumerate([(-170, -170), (170, -170), (0, 170)]):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"tripod_foot_{i}", 40, 40, 20), *ALUMINIUM),
                x=lx,
                y=ly,
                z=0,
            )
        )
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 380, 380, 20), *ALUMINIUM), z=20))

    with s3d.facets(18):
        # Twin vertical support columns + gimbal yoke
        for i, cx in enumerate([-140, 140]):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"support_col_{i}", 32, 32, 220), *ALUMINIUM),
                    x=cx,
                    y=0,
                    z=40,
                )
            )
        parts.append(s3d.at(s3d.material(s3d.box("gimbal_yoke", 310, 36, 36), *ALUMINIUM), z=260))

        # Glowing plasma ring + 10 copper induction coils
        with s3d.facets(12):
            plasma_ring = s3d.torus("plasma_ring", 220, 26)
        parts.append(s3d.at(s3d.material(plasma_ring, *PLASMA), z=278))

        for i in range(10):
            ang = i * 36
            rad = 132
            cx = round(rad * math.cos(math.radians(ang)))
            cy = round(rad * math.sin(math.radians(ang)))
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"coil_{i}", 24, 24, 120), *COPPER),
                    x=cx,
                    y=cy,
                    z=218,
                )
            )

        # Rear power leads
        for i, cx in enumerate([-90, 90]):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"power_lead_{i}", 16, 16, 200), *DARK_STEEL),
                    x=cx,
                    y=140,
                    z=40,
                )
            )

    return s3d.assembly("fusion_arc_reactor_stand", *parts)
