"""Chunky faceted marshmallow oval toadstool mushroom squishy plushie."""
import math
import sand3d as s3d

CREAM = ("velvet", "#F3EDE0")
CRIMSON = ("velvet", "#D23E38")
WHITE = ("velvet", "#F8F8F8")
CHEEK = ("velvet", "#F09CA8")
BLACK = ("plastic", "#1E2025")


def build():
    parts = []
    # Plump cream lower stalk belly seated flat at z=0
    with s3d.facets(12):
        r0 = s3d.at(s3d.circle(154), z=0)
        r1 = s3d.at(s3d.circle(196), z=68)
        r2 = s3d.at(s3d.circle(176), z=142)
        stalk = s3d.material(s3d.loft("mushroom_stalk_belly", r0, r1, r2), *CREAM)
        parts.append(stalk)

        # Overhanging crimson mushroom dome cap (240 mm dia, top at z=270)
        cap = s3d.at(
            s3d.material(s3d.dome("mushroom_crimson_cap", 240, 120), *CRIMSON),
            z=134,
        )
        parts.append(cap)

    # 7 proud chunky white velvet dots on the cap (top dot reaches z=270)
    with s3d.facets(6):
        top_dot = s3d.at(
            s3d.material(s3d.sphere("mushroom_dot_top", 36), *WHITE),
            z=234,
        )
        parts.append(top_dot)
        for i in range(6):
            ang = math.radians(i * 60)
            dx = int(round(78 * math.cos(ang)))
            dy = int(round(78 * math.sin(ang)))
            dot = s3d.at(
                s3d.material(s3d.sphere(f"mushroom_dot_{i + 1}", 34), *WHITE),
                x=dx,
                y=dy,
                z=182,
            )
            parts.append(dot)

        # Black bead eyes and rosy cheeks on stalk
        for side, sx in [("left", -36), ("right", 36)]:
            eye = s3d.at(
                s3d.material(s3d.sphere(f"mushroom_eye_{side}", 16), *BLACK),
                x=sx,
                y=-92,
                z=86,
            )
            cheek = s3d.at(
                s3d.material(s3d.cylinder(f"mushroom_cheek_{side}", 24, 10), *CHEEK),
                x=int(round(sx * 1.45)),
                y=-86,
                z=68,
                rx=90,
            )
            parts.extend([eye, cheek])

    return s3d.assembly("plush_squish_mushroom", *parts)
