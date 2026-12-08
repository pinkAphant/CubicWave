import math
import sand3d as s3d

CYAN = ("fabric", "#38BDF8")
GOLD = ("fabric", "#D4A843")
PINK = ("fabric", "#EC4899")
OAK = ("oak", "#B5895A")


def build():
    with s3d.facets(8):
        core = s3d.at(s3d.material(s3d.sphere("star_polyhedron_core", 220), *CYAN), z=210)
        cones = []
        for i in range(7):
            a = math.radians(i * 360 / 7)
            x = round(105 * math.cos(a))
            z = round(294 + 105 * math.sin(a))
            cone = s3d.material(s3d.cone(f"star_foil_cone_{i+1}", 90, 178, d2=8), *GOLD)
            cones.append(s3d.at(cone, x=x, y=0, z=z, ry=round(90 - math.degrees(a))))
        streamers = []
        for i, x in enumerate((-90, 0, 90)):
            streamers.append(s3d.at(s3d.material(s3d.box(f"star_streamer_{i+1}", 22, 12, 250), *(PINK if i == 1 else GOLD)), x=x, z=0))
        moving = s3d.group("star_swing_group", core, *cones, *streamers)
        anchor = s3d.at(s3d.material(s3d.cylinder("star_rope_anchor", 24, 20), *OAK), z=560)
    rope = s3d.at(s3d.material(s3d.cylinder("star_suspension_rope", 16, 131), *OAK), z=425)
    s3d.joint("rope_swing", moving, on=s3d.bbox(anchor, "+Z"), kind="revolute", axis="Y", range=(-20, 20))
    return s3d.assembly("party_pinata_star_metallic", anchor, rope, moving)
