"""Open flip-top painted_metal cigarette pack with brass foil liner and five cigarettes."""
import sand3d as s3d

PACK_W = 56
PACK_D = 22
PACK_H = 84
WALL_T = 2

RED_METAL = ("painted_metal", "#c43228")
BRASS = ("brass", "#d8b85a")
FABRIC = ("fabric", "#f4f0e6")


def build():
    parts = []
    # Hollowed open-top pack body (z=0..84)
    outer = s3d.at(s3d.material(s3d.box("pack_body_outer", PACK_W, PACK_D, PACK_H), *RED_METAL), z=0)
    cavity = s3d.at(s3d.box("pack_body_cavity", PACK_W - 2 * WALL_T, PACK_D - 2 * WALL_T, PACK_H), z=WALL_T)
    body = s3d.cut(outer, cavity)
    parts.append(body)

    # Brass foil liner inside
    liner = s3d.at(s3d.material(s3d.box("brass_foil_liner", PACK_W - 2 * WALL_T - 2, PACK_D - 2 * WALL_T - 2, 24), *BRASS), z=WALL_T)
    parts.append(liner)

    # Hinged flip-top lid tilted back 115 degrees around rear top edge (y=+11, z=84)
    lid = s3d.at(
        s3d.material(s3d.box("flip_top_lid", PACK_W, PACK_D, 10), *RED_METAL),
        y=PACK_D // 2 - 5,
        z=PACK_H - 5,
        rx=115,
    )
    parts.append(lid)

    # Five fabric cigarettes protruding from top (z=84..108)
    with s3d.facets(6):
        for i in range(5):
            cx = -18 + i * 9
            stick = s3d.at(
                s3d.material(s3d.cylinder(f"cigarette_{i}", 7, 24), *FABRIC),
                x=cx,
                y=0,
                z=PACK_H,
            )
            parts.append(stick)

    return s3d.assembly("cig_pack_fliptop_open", *parts)
