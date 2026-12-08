"""Metric 800x800x1800 mm oak grandfather clock seated at z=0: oak case, brass pendulum, glass face."""
import sand3d as s3d

OAK = ("oak", "#7A5230")
BRASS = ("brass", "#D8A84E")
FACE = ("ceramic", "#F4EEDB")
GLASS = ("glass", "#DCEEF2")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 800, 800, 120), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("hood", 800, 800, 420), *OAK), z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("hood_crown", 800, 800, 60), *OAK), z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("left_pillar", 120, 120, 1260), *OAK), x=-320, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("right_pillar", 120, 120, 1260), *OAK), x=320, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("back_panel", 520, 60, 1260), *OAK), y=370, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("dial_bezel", 520, 60, 520), *BRASS), y=-370, z=1460))
    parts.append(s3d.at(s3d.material(s3d.box("dial_face", 420, 20, 420), *FACE), y=-390, z=1510))
    parts.append(s3d.at(s3d.material(s3d.box("hour_hand", 24, 16, 140), *STEEL), y=-400, z=1640))
    parts.append(s3d.at(s3d.material(s3d.box("minute_hand", 140, 16, 24), *STEEL), x=70, y=-400, z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("pendulum_rod", 24, 24, 620), *BRASS), y=120, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("pendulum_bob", 180, 40, 180), *BRASS), y=120, z=560))
    parts.append(s3d.at(s3d.material(s3d.box("glass_door", 520, 16, 1180), *GLASS), y=-370, z=140))
    return s3d.assembly("app_93fa285d", *parts)
