"""pit_lane_racing_suit_valet_rack — 580x440x1620 mm paddock driver firesuit hanging valet stand.

`steel` (#282c30) T-bar stand holding a `fabric` (#eae8e0) and (#c82824) quilted Nomex race suit on hanger.
"""
import sand3d as s3d

STEEL = ("steel", "#282C30")
CREAM = ("fabric", "#EAE8E0")
RED = ("fabric", "#C82824")
CHROME = ("chrome", "#D8DEE4")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("valet_base", 320, 24), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("valet_post", 40, 1596), *STEEL), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("valet_bar", 28, 580), *STEEL), x=-290, z=1606, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hanger_hook", 12, 120), *CHROME), z=1500))
        parts.append(s3d.at(s3d.material(s3d.box("hanger_bar", 420, 20, 20), *CHROME), z=1480))
        parts.append(s3d.at(s3d.material(s3d.box("suit_torso", 420, 90, 560), *CREAM), z=920))
        parts.append(s3d.at(s3d.material(s3d.box("suit_stripe", 420, 96, 120), *RED), z=1240))
        parts.append(s3d.at(s3d.material(s3d.box("suit_leg_l", 170, 80, 900), *CREAM), x=-105, z=20))
        parts.append(s3d.at(s3d.material(s3d.box("suit_leg_r", 170, 80, 900), *CREAM), x=105, z=20))
        parts.append(s3d.at(s3d.material(s3d.box("suit_arm_l", 110, 70, 520), *RED), x=-265, z=960))
        parts.append(s3d.at(s3d.material(s3d.box("suit_arm_r", 110, 70, 520), *RED), x=265, z=960))
    return s3d.assembly("pit_lane_racing_suit_valet_rack", *parts)
