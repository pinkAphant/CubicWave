"""Galvanized corrugated steel alley trash can with hinged dome lid (520x520x790 mm).

Tapered 12-facet fluted brushed-steel hollow tub (d=420 base to d=500 rim) with 12
proud vertical corrugation ribs and twin side bail handles, capped by a stepped domed
lid with top U-handle on a rear hinge (joint lid_hinge, revolute axis -X, 0..115 deg).
Smashable dynamic prop.
"""
import math

import sand3d as s3d

PIECE_META = {
    "dynamic_root": True,
    "mass_kg": {"corrugated_tub": 7.0},
}

GALV = ("brushed_steel", "#A8AEB4")
STEEL = ("steel", "#7A8086")


def build():
    with s3d.facets(12):
        tub = s3d.loft("corrugated_tub",
                       s3d.at(s3d.polygon(12, 420), z=0),
                       s3d.at(s3d.polygon(12, 500), z=680))
        tub = s3d.cut(tub, s3d.loft("tub_void",
                                    s3d.at(s3d.polygon(12, 384), z=18),
                                    s3d.at(s3d.polygon(12, 464), z=690)))
    tub = s3d.material(tub, *GALV)
    parts = [tub]

    for k in range(12):
        a = math.radians(k * 30 + 15)
        rib = s3d.at(s3d.material(s3d.box("corrugation_rib", 20, 20, 640), *GALV),
                     x=228 * math.cos(a), y=228 * math.sin(a), z=20, rz=k * 30 + 15)
        parts.append(rib)

    for sx in (-1, 1):
        pin_f = s3d.at(s3d.material(s3d.box("bail_pin", 36, 14, 14), *STEEL),
                       x=sx * 240, y=-55, z=400)
        pin_b = s3d.at(s3d.material(s3d.box("bail_pin", 36, 14, 14), *STEEL),
                       x=sx * 240, y=55, z=400)
        bar = s3d.at(s3d.material(s3d.box("bail_bar", 14, 106, 14), *STEEL),
                     x=sx * 252, y=0, z=406)
        parts += [pin_f, pin_b, bar]

    with s3d.facets(12):
        disc = s3d.cylinder("lid_disc", 520, 24)
        dome = s3d.at(s3d.dome("lid_dome", 440, 48), z=24)
    post_l = s3d.at(s3d.box("lid_handle_post", 14, 14, 30), y=-38, z=66)
    post_r = s3d.at(s3d.box("lid_handle_post", 14, 14, 30), y=38, z=66)
    grip = s3d.at(s3d.box("lid_handle_grip", 14, 90, 14), z=96)
    lid = s3d.join(disc, dome, post_l, post_r, grip)
    lid = s3d.material(lid, *GALV)
    lid = s3d.at(lid, z=680)
    lid = s3d.joint("lid_hinge", lid,
                    on=s3d.bbox(tub, "+Y+Z"),
                    kind="revolute", axis="-X", range=(0, 115))
    parts.append(lid)

    return s3d.assembly("trash_can_corrugated_steel", *parts)
