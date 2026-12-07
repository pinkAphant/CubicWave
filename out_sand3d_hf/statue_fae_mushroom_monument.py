"""Whimsical stylized mushroom & fae folklore plaza monument (3000x3000x3600 mm)."""
import math
import sand3d as s3d

ROCK = ("rock", "#666B70")
MOSS = ("moss", "#4A783C")
CONCRETE = ("concrete", "#B4B6B0")
MARBLE = ("marble", "#EAE5DA")
CRIMSON = ("ceramic", "#B82A26")
AMBER = ("light", "#FFBF4D")


def build():
    parts = []

    # C12 3000x3000 pad & tiered moss-rimmed faceted rock mound (z = 0 .. 560)
    pad = s3d.at(
        s3d.material(s3d.box("monument_pad", 3000, 3000, 160), *CONCRETE),
        x=0,
        y=0,
        z=0,
    )
    with s3d.facets(10):
        mound_1 = s3d.at(
            s3d.material(s3d.cylinder("rock_mound_1", 2850, 220), *ROCK),
            x=0,
            y=0,
            z=156,
        )
        moss_rim = s3d.at(
            s3d.material(s3d.cylinder("moss_rim", 2420, 120), *MOSS),
            x=0,
            y=0,
            z=370,
        )
        mound_2 = s3d.at(
            s3d.material(s3d.cylinder("rock_mound_2", 1840, 120), *ROCK),
            x=0,
            y=0,
            z=440,
        )
        parts.extend([pad, mound_1, moss_rim, mound_2])

    # 5 stepped concrete fairy-ring stepping slabs
    for i in range(5):
        ang = math.radians(i * 68)
        slab = s3d.at(
            s3d.material(s3d.box(f"fairy_slab_{i}", 420, 360, 110), *CONCRETE),
            x=1000 * math.cos(ang),
            y=1000 * math.sin(ang),
            z=320 + i * 32,
            rz=i * 68,
        )
        parts.append(slab)

    # Three clustered toadstool stalks & 10-facet crimson ceramic caps with cream spots & amber glow
    mushrooms = [
        ("main", 0, 0, 540, 2600, 420, 1780, 1000, 0, 0),
        ("left", -680, -320, 460, 1550, 260, 1080, 620, 0, -14),
        ("right", 620, 340, 460, 1180, 220, 860, 480, 10, 12),
    ]
    with s3d.facets(10):
        for name, mx, my, z0, z1, stalk_d, cap_d, cap_h, rx_a, ry_a in mushrooms:
            stalk = s3d.at(
                s3d.material(
                    s3d.cone(f"{name}_stalk", stalk_d, z1 - z0 + 120, d2=int(stalk_d * 0.72)),
                    *MARBLE,
                ),
                x=mx,
                y=my,
                z=z0,
                rx=rx_a,
                ry=ry_a,
            )
            glow_ring = s3d.at(
                s3d.material(s3d.cylinder(f"{name}_glow_gills", int(cap_d * 0.78), 80), *AMBER),
                x=mx,
                y=my,
                z=z1 - 40,
            )
            cap = s3d.at(
                s3d.material(s3d.dome(f"{name}_cap", cap_d, cap_h), *CRIMSON),
                x=mx,
                y=my,
                z=z1,
            )
            parts.extend([stalk, glow_ring, cap])

            # Raised cream marble spots on the crimson cap
            for s_i in range(4):
                s_ang = math.radians(s_i * 90 + 25)
                spot = s3d.at(
                    s3d.material(s3d.sphere(f"{name}_spot_{s_i}", int(cap_d * 0.14)), *MARBLE),
                    x=mx + cap_d * 0.25 * math.cos(s_ang),
                    y=my + cap_d * 0.25 * math.sin(s_ang),
                    z=z1 + cap_h * 0.68,
                )
                parts.append(spot)

    return s3d.assembly("statue_fae_mushroom_monument", *parts)
