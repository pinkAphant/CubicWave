"""Four-way downtown intersection pedestal traffic signal totem (640x640x3600mm)."""
import sand3d as s3d

HEAD = ("painted_metal", "#E6A800")
POLE = ("steel", "#343A40")
TRIM = ("painted_metal", "#22262C")
RED = ("light", "#FF2A2A")
AMBER = ("light", "#FFAA00")
GREEN = ("light", "#18E860")
WHITE = ("light", "#F0F8FF")
CONCRETE = ("concrete", "#9AA0A6")


def build():
    parts = []
    # Four-way intersection pedestal with 4 directional signal faces
    parts.append(s3d.material(s3d.box("ped_1", 460, 460, 320), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.cylinder("pole_2", 140, 2320), *POLE), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("cluster_3", 560, 560, 920), *HEAD), z=2640))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_f_4", 180, 36), *RED), y=-284, z=3400, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_b_5", 180, 36), *RED), y=284, z=3400, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_l_6", 180, 36), *RED), x=-284, z=3400, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_r_7", 180, 36), *RED), x=284, z=3400, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_f_8", 180, 36), *AMBER), y=-284, z=3100, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_b_9", 180, 36), *AMBER), y=284, z=3100, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_l_10", 180, 36), *AMBER), x=-284, z=3100, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_r_11", 180, 36), *AMBER), x=284, z=3100, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_f_12", 180, 36), *GREEN), y=-284, z=2800, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_b_13", 180, 36), *GREEN), y=284, z=2800, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_l_14", 180, 36), *GREEN), x=-284, z=2800, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("l_r_15", 180, 36), *GREEN), x=284, z=2800, ry=90))
    return s3d.assembly("traffic_signal_4way_totem", *parts)
