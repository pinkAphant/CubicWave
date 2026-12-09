"""Vertical farmhouse harvest porch sign pillar seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
PINE = ("pine", "#EAE4D8")
PUMPKIN = ("plastic", "#E66A1E")
BOW = ("leaf", "#C84A24")


def build():
    parts = []
    # Slatted oak planter box (380 x 380 x 320)
    parts.append(s3d.at(s3d.material(s3d.box("planter_floor", 380, 380, 32), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("planter_wall_f", 380, 32, 288), *OAK), y=-174, z=32))
    parts.append(s3d.at(s3d.material(s3d.box("planter_wall_b", 380, 32, 288), *OAK), y=174, z=32))
    parts.append(s3d.at(s3d.material(s3d.box("planter_wall_l", 32, 316, 288), *OAK), x=-174, z=32))
    parts.append(s3d.at(s3d.material(s3d.box("planter_wall_r", 32, 316, 288), *OAK), x=174, z=32))

    # Mini pumpkins inside planter
    with s3d.facets(8):
        for i, (px, py) in enumerate(((-80, -60), (70, 50), (0, -20))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"mini_pumpkin_{i}", 110), *PUMPKIN), x=px, y=py, z=220))

    # Pine plank board rising to z=1480
    parts.append(s3d.at(s3d.material(s3d.box("sign_board", 260, 44, 1160), *PINE), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("sign_cap", 300, 56, 40), *OAK), z=1440))

    # Top leaf bow
    parts.append(s3d.at(s3d.material(s3d.box("bow_knot", 48, 48, 48), *BOW), z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("bow_loop_l", 90, 24, 64), *BOW), x=-65, z=1370))
    parts.append(s3d.at(s3d.material(s3d.box("bow_loop_r", 90, 24, 64), *BOW), x=65, z=1370))

    return s3d.assembly("sd_harvest_firepit_porch_harvest_welcome_pillar", *parts)
