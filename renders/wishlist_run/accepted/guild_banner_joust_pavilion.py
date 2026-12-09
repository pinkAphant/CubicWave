"""Tournament joust pavilion flag with quartered heraldic fabric."""
import sand3d as s3d

OAK = ("oak", "#704A2C")
BRASS = ("brass", "#D8A84E")
GOLD = ("fabric", "#E8B428")
RED = ("fabric", "#C8242C")

WIDTH = 720
DEPTH = 720
HEIGHT = 2560


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("pavilion_plinth", 320, 80), *OAK), z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("oak_pole", 64, 2420), *OAK), z=80)
        orb = s3d.at(s3d.material(s3d.sphere("brass_orb_tip", 100), *BRASS), z=2460)
        crossbar = s3d.at(s3d.material(s3d.cylinder("flag_crossbar", 36, 620), *OAK), x=300, y=0, z=2320, ry=90)
        parts.extend([base, pole, orb, crossbar])

    # Quartered 600x600 heraldic flag (x=32..632, z=1680..2280)
    q1 = s3d.at(s3d.material(s3d.box("flag_gold_q1", 300, 16, 300), *GOLD), x=182, z=1980)
    q2 = s3d.at(s3d.material(s3d.box("flag_red_q2", 300, 16, 300), *RED), x=482, z=1980)
    q3 = s3d.at(s3d.material(s3d.box("flag_red_q3", 300, 16, 300), *RED), x=182, z=1680)
    q4 = s3d.at(s3d.material(s3d.box("flag_gold_q4", 300, 16, 300), *GOLD), x=482, z=1680)
    parts.extend([q1, q2, q3, q4])

    return s3d.assembly("guild_banner_joust_pavilion", *parts)
