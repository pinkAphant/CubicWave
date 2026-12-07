"""Chunky faceted marshmallow spooky-cute ghost squishy plushie."""
import math
import sand3d as s3d

WHITE = ("velvet", "#F6F7FA")
BLACK = ("plastic", "#1E2025")
BLUSH = ("velvet", "#C8B4E3")


def build():
    parts = []
    # 6 rounded scalloped skirt lobes seated at z=0
    with s3d.facets(8):
        for i in range(6):
            ang = math.radians(i * 60)
            lx = int(round(68 * math.cos(ang)))
            ly = int(round(68 * math.sin(ang)))
            lobe = s3d.at(
                s3d.material(s3d.cylinder(f"ghost_skirt_lobe_{i + 1}", 64, 44), *WHITE),
                x=lx,
                y=ly,
                z=0,
            )
            parts.append(lobe)

    # Snow-white teardrop blob body (230 mm dia)
    with s3d.facets(12):
        r0 = s3d.at(s3d.circle(206), z=20)
        r1 = s3d.at(s3d.circle(230), z=96)
        r2 = s3d.at(s3d.circle(172), z=190)
        r3 = s3d.at(s3d.circle(78), z=256)
        r4 = s3d.at(s3d.circle(26), z=270)
        body = s3d.material(s3d.loft("ghost_teardrop_body", r0, r1, r2, r3, r4), *WHITE)
        parts.append(body)

    with s3d.facets(8):
        # Twin tiny raised side arm nubs reaching width 230 mm
        for side, sx in [("left", -97), ("right", 97)]:
            arm = s3d.at(
                s3d.material(s3d.sphere(f"ghost_arm_{side}", 36), *WHITE),
                x=sx,
                z=120,
            )
            parts.append(arm)

    with s3d.facets(6):
        # Big oval matte-black eyes and lavender blush cheek discs
        for side, sx in [("left", -34), ("right", 34)]:
            eye = s3d.at(
                s3d.material(s3d.sphere(f"ghost_eye_{side}", 24), *BLACK),
                x=sx,
                y=-86,
                z=162,
            )
            cheek = s3d.at(
                s3d.material(s3d.cylinder(f"ghost_blush_{side}", 28, 10), *BLUSH),
                x=int(round(sx * 1.45)),
                y=-82,
                z=140,
                rx=90,
            )
            parts.extend([eye, cheek])

    return s3d.assembly("plush_squish_ghost", *parts)
