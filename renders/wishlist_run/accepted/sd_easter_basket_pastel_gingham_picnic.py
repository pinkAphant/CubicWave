"""Pastel Easter picnic hamper with twin hinged lids and gingham liner."""
import sand3d as s3d

PINE = ("pine", "#C89E62")
GINGHAM = ("fabric", "#F4B8CC")
LEATHER = ("leather", "#8C5E3A")

W, D, H = 460, 340, 340


def build():
    parts = []
    # Hollow woven pine hamper body (z=0..240)
    body_outer = s3d.at(s3d.material(s3d.box("hamper_body", 460, 340, 240), *PINE), z=0)
    body_cav = s3d.at(s3d.box("hamper_cavity", 420, 300, 220), z=20)
    parts.append(s3d.cut(body_outer, body_cav))

    # Pink gingham cloth liner inside
    liner = s3d.at(s3d.material(s3d.box("gingham_liner", 416, 296, 180), *GINGHAM), z=20)
    parts.append(liner)

    # Twin hinged lids (z=240..280)
    lid_l = s3d.at(s3d.material(s3d.box("lid_left", 228, 340, 40), *PINE), x=-115, z=240)
    lid_r = s3d.at(s3d.material(s3d.box("lid_right", 228, 340, 40), *PINE), x=115, z=240)
    s3d.joint("lid_l_hinge", lid_l, on=s3d.bbox(body_outer, "-X+Z"), kind="revolute", axis="Y", range=(0, 95))
    s3d.joint("lid_r_hinge", lid_r, on=s3d.bbox(body_outer, "+X+Z"), kind="revolute", axis="Y", range=(-95, 0))
    parts.extend([lid_l, lid_r])

    # Leather strap handle arching over the top (z=280..340)
    strap_l = s3d.at(s3d.material(s3d.box("leather_strap_l", 24, 24, 60), *LEATHER), x=-60, z=280)
    strap_r = s3d.at(s3d.material(s3d.box("leather_strap_r", 24, 24, 60), *LEATHER), x=60, z=280)
    strap_top = s3d.at(s3d.material(s3d.box("leather_strap_top", 144, 24, 20), *LEATHER), z=320)
    parts.extend([strap_l, strap_r, strap_top])

    return s3d.assembly("sd_easter_basket_pastel_gingham_picnic", *parts)
