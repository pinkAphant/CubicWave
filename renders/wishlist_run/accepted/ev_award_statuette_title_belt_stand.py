"""Stylized low-poly title belt award statuette on an oak easel rack."""
import sand3d as s3d

OAK = ("oak", "#7A502C")
LEATHER = ("leather", "#1C1E22")
BRASS = ("brass", "#E8C038")


def build():
    parts = []
    # Oak easel rack seated at z=0
    base = s3d.at(s3d.material(s3d.box("oak_easel_base", 320, 220, 36), *OAK), z=0)
    post_l = s3d.at(s3d.material(s3d.box("oak_easel_post_l", 36, 44, 384), *OAK), x=-120, z=36)
    post_r = s3d.at(s3d.material(s3d.box("oak_easel_post_r", 36, 44, 384), *OAK), x=120, z=36)
    crossbar = s3d.at(s3d.material(s3d.box("oak_easel_crossbar", 280, 44, 36), *OAK), z=384)
    parts.extend([base, post_l, post_r, crossbar])

    # Arched heavyweight leather belt draped over crossbar
    belt_main = s3d.at(s3d.material(s3d.box("leather_belt_main", 360, 28, 180), *LEATHER), z=180)
    belt_arch = s3d.at(s3d.material(s3d.box("leather_belt_arch", 220, 32, 60), *LEATHER), z=360)
    parts.extend([belt_main, belt_arch])

    # 5 brass plates across the belt
    with s3d.facets(8):
        for i in range(5):
            px = -140 + i * 70
            plate = s3d.at(
                s3d.material(s3d.cylinder(f"brass_belt_plate_{i}", 56, 16), *BRASS),
                x=px,
                y=-14,
                z=270,
                rx=90,
            )
            parts.append(plate)

    return s3d.assembly("ev_award_statuette_title_belt_stand", *parts)
