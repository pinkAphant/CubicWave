"""Railway grade-crossing twin red-flasher wigwag signal pole (1400x460x3600mm)."""
import sand3d as s3d

HEAD = ("painted_metal", "#E8ECEF")
POLE = ("steel", "#22262C")
TRIM = ("painted_metal", "#D62828")
RED = ("light", "#FF2A2A")
AMBER = ("light", "#FFAA00")
GREEN = ("light", "#18E860")
WHITE = ("light", "#F0F8FF")
CONCRETE = ("concrete", "#9AA0A6")


def build():
    parts = []
    # Railway grade-crossing signal with crossbuck X and twin red flashers
    parts.append(s3d.material(s3d.box("foot_1", 420, 420, 220), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.cylinder("pole_2", 130, 3380), *POLE), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("cross_bar_3", 1240, 90, 90), *TRIM), z=2320))
    parts.append(s3d.at(s3d.material(s3d.cylinder("backplate_4", 360, 40), *TRIM), x=-460, y=-60, z=2365, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("red_lamp_5", 220, 50), *RED), x=-460, y=-80, z=2365, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("backplate_6", 360, 40), *TRIM), x=460, y=-60, z=2365, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("red_lamp_7", 220, 50), *RED), x=460, y=-80, z=2365, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("x_arm1_8", 1120, 30, 150), *HEAD), y=-80, z=3040, ry=45))
    parts.append(s3d.at(s3d.material(s3d.box("x_arm2_9", 1120, 30, 150), *HEAD), y=-80, z=3040, ry=-45))
    return s3d.assembly("traffic_signal_rail_wigwag", *parts)
