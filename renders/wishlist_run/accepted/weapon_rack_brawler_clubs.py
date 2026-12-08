"""Tavern Brawler Club & Mace Rack 940x440x1180 mm seated at z=0: iron-banded oak crib holding spiked steel maces, morningstars, and studded clubs."""
import sand3d as s3d

OAK = ("oak", "#644026")
IRON = ("steel", "#525860")
GRIP = ("leather", "#3A2820")


def build():
    parts = []
    # Oak crib base + uprights + top rail
    parts.append(s3d.at(s3d.material(s3d.box("crib_base", 940, 440, 60), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 60, 60, 1120), *OAK), x=-440, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 60, 60, 1120), *OAK), x=440, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 940, 60, 60), *OAK), z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("mid_rail", 820, 40, 40), *OAK), y=100, z=620))

    # 4 hanging brawler weapons (3 maces/clubs + 1 morningstar)
    with s3d.facets(8):
        for i, wx in enumerate((-280, -95, 95, 280)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wpn_grip_{i}", 34, 320), *GRIP), x=wx, y=-40, z=220))
            if i == 3:
                parts.append(s3d.at(s3d.material(s3d.sphere(f"morningstar_{i}", 110), *IRON), x=wx, y=-40, z=540))
            else:
                parts.append(s3d.at(s3d.material(s3d.cone(f"club_head_{i}", 90, 260, d2=40), *IRON), x=wx, y=-40, z=540))

    return s3d.assembly("weapon_rack_brawler_clubs", *parts)
