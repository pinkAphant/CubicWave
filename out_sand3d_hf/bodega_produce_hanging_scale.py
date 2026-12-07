"""Ceiling-suspended supermarket produce dial scale with hanging fruit pan."""
import math
import sand3d as s3d

CHROME = ("chrome", "#D4DCE0")
CERAMIC = ("ceramic", "#F4F4EE")
RED = ("plastic", "#C82824")
STEEL = ("brushed_steel", "#C2C8CE")


def build():
    parts = []
    # Top steel suspension ring and rod (z=530..680)
    with s3d.facets(8):
        top_ring = s3d.at(
            s3d.material(s3d.torus("scale_top_ring", 44, 10), *STEEL),
            z=653,
            rx=90,
        )
        top_rod = s3d.at(
            s3d.material(s3d.cylinder("scale_top_rod", 16, 105), *STEEL),
            z=530,
        )
        parts.extend([top_ring, top_rod])

    # Double-sided circular chrome dial drum (d=240, t=70, facets(16)) centered at z=415
    with s3d.facets(16):
        drum = s3d.at(
            s3d.material(s3d.cylinder("scale_dial_drum", 240, 70), *CHROME),
            y=35,
            z=415,
            rx=90,
        )
        parts.append(drum)

    # White ceramic dial faces and red pointer bars (front -Y and back +Y)
    with s3d.facets(12):
        for side, fy, py in [("front", -32, -40), ("back", 42, 43)]:
            face = s3d.at(
                s3d.material(s3d.cylinder(f"scale_dial_face_{side}", 200, 10), *CERAMIC),
                y=fy,
                z=415,
                rx=90,
            )
            parts.append(face)
            pointer = s3d.at(
                s3d.material(s3d.box(f"scale_pointer_{side}", 12, 10, 86), *RED),
                y=py,
                z=415,
                ry=25,
            )
            parts.append(pointer)

    # Lower stem & 3 suspension rods down to shallow dish brushed_steel fruit pan (d=340, h=50)
    with s3d.facets(8):
        lower_stem = s3d.at(
            s3d.material(s3d.cylinder("scale_lower_stem", 16, 100), *STEEL),
            z=205,
        )
        yoke_hub = s3d.at(
            s3d.material(s3d.cylinder("scale_yoke_hub", 48, 22), *STEEL),
            z=210,
        )
        parts.extend([lower_stem, yoke_hub])
        for i in range(3):
            ang = math.radians(i * 120)
            rx_end = int(round(135 * math.cos(ang)))
            ry_end = int(round(135 * math.sin(ang)))
            arm = s3d.at(
                s3d.material(s3d.box(f"scale_yoke_arm_{i + 1}", 124, 12, 12), *STEEL),
                x=int(round(82 * math.cos(ang))),
                y=int(round(82 * math.sin(ang))),
                z=215,
                rz=i * 120,
            )
            rod = s3d.at(
                s3d.material(s3d.cylinder(f"scale_pan_rod_{i + 1}", 10, 185), *STEEL),
                x=rx_end,
                y=ry_end,
                z=36,
            )
            parts.extend([arm, rod])

    # Shallow dish brushed_steel fruit pan (d=340, h=50, facets(12)) at z=0..50
    with s3d.facets(12):
        pan_outer = s3d.at(
            s3d.material(s3d.cone("scale_fruit_pan", 240, 50, d2=340), *STEEL),
            z=0,
        )
        pan_cav = s3d.at(
            s3d.cone("scale_pan_cavity", 210, 36, d2=306),
            z=14,
        )
        pan = s3d.cut(pan_outer, pan_cav)
        parts.append(pan)

    return s3d.assembly("bodega_produce_hanging_scale", *parts)
