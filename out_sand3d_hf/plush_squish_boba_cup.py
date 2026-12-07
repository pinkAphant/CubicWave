"""Chunky faceted marshmallow milk-tea boba cup squishy plushie."""
import math
import sand3d as s3d

CARAMEL = ("velvet", "#D9B382")
PEARL = ("velvet", "#33241D")
WHIP = ("velvet", "#F5F4F0")
STRAW = ("velvet", "#4AC0C0")
CHEEK = ("velvet", "#E88B94")
BLACK = ("plastic", "#1E2025")


def build():
    parts = []
    # Tapered caramel-tan velvet cup body seated flat at z=0
    with s3d.facets(12):
        r0 = s3d.at(s3d.circle(156), z=0)
        r1 = s3d.at(s3d.circle(210), z=110)
        r2 = s3d.at(s3d.circle(196), z=190)
        cup = s3d.material(s3d.loft("boba_cup_body", r0, r1, r2), *CARAMEL)
        parts.append(cup)

        # Fluffy white velvet domed whipped cap rim
        whip = s3d.at(
            s3d.material(s3d.dome("boba_whipped_cap", 204, 62), *WHIP),
            z=184,
        )
        parts.append(whip)

        # Fat 30 mm dia turquoise boba straw sticking out the crown to z=310
        straw = s3d.at(
            s3d.material(s3d.cylinder("boba_straw", 30, 76), *STRAW),
            z=234,
        )
        parts.append(straw)

    # 8 proud dark espresso tapioca pearl bumps near the base
    with s3d.facets(6):
        for i in range(8):
            ang = math.radians(i * 45)
            px = int(round(82 * math.cos(ang)))
            py = int(round(82 * math.sin(ang)))
            pearl = s3d.at(
                s3d.material(s3d.sphere(f"boba_pearl_{i + 1}", 26), *PEARL),
                x=px,
                y=py,
                z=20,
            )
            parts.append(pearl)

        # Cute bead eyes + rosy cheeks
        for side, sx in [("left", -36), ("right", 36)]:
            eye = s3d.at(
                s3d.material(s3d.sphere(f"boba_eye_{side}", 16), *BLACK),
                x=sx,
                y=-98,
                z=136,
            )
            cheek = s3d.at(
                s3d.material(s3d.cylinder(f"boba_cheek_{side}", 24, 10), *CHEEK),
                x=int(round(sx * 1.4)),
                y=-92,
                z=116,
                rx=90,
            )
            parts.extend([eye, cheek])

    return s3d.assembly("plush_squish_boba_cup", *parts)
