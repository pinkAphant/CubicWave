"""Weathered oak grandfather clock seated at z=0: tall stepped case with plinth base and arched bonnet, brass pendulum bob, weights, and bezel, glass dial door."""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
BRASS = ("brass", "#D4A843")
GLASS = ("glass", "#CFE8F0")
DIAL = ("ceramic", "#F2EDE0")


def build():
    parts = []
    # stepped plinth base (z=0..120)
    parts.append(s3d.material(s3d.box("plinth_lower", 500, 320, 60), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("plinth_upper", 460, 280, 60), z=60), *OAK))
    # tall case body (z=120..1620)
    parts.append(s3d.material(s3d.at(s3d.box("case_back", 440, 40, 1500), y=120, z=120), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("case_side_l", 40, 280, 1500), x=-200, z=120), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("case_side_r", 40, 280, 1500), x=200, z=120), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("case_top", 440, 280, 40), z=1580), *OAK))
    # front lower panel + glass dial door (z=120..1100)
    parts.append(s3d.material(s3d.at(s3d.box("front_lower_panel", 440, 30, 980), y=-125, z=120), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("dial_door_glass", 380, 12, 420), y=-125, z=1100), *GLASS))
    parts.append(s3d.material(s3d.at(s3d.box("dial_door_rail_top", 440, 30, 60), y=-125, z=1520), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("dial_door_rail_bot", 440, 30, 60), y=-125, z=1040), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("dial_door_stile_l", 60, 30, 420), x=-190, y=-125, z=1100), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("dial_door_stile_r", 60, 30, 420), x=190, y=-125, z=1100), *OAK))
    # arched bonnet (z=1620..1950)
    parts.append(s3d.material(s3d.at(s3d.box("bonnet_base", 460, 300, 60), z=1620), *OAK))
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("bonnet_arch", 420, 260), rx=90, z=1740), *OAK))
    # brass dial bezel + face
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("dial_bezel", 300, 24), rx=90, y=-110, z=1310), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("dial_face", 260, 12), rx=90, y=-118, z=1310), *DIAL))
    # brass pendulum bob + weights hanging in the trunk
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("pendulum_rod", 16, 500), x=0, y=0, z=560), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("pendulum_bob", 120, 30), rx=90, x=0, y=15, z=500), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("weight_left", 60, 200), x=-120, y=0, z=300), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("weight_right", 60, 200), x=120, y=0, z=300), *BRASS))
    return s3d.assembly("app_f2b5e483", *parts)
