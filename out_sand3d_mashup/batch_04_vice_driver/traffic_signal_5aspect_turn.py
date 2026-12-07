"""5-aspect left-turn arrow expressway traffic signal mast (2800x480x4900mm)."""
import sand3d as s3d

HEAD = ("painted_metal", "#22262C")
POLE = ("steel", "#9EA6AE")
TRIM = ("painted_metal", "#F4B400")
RED = ("light", "#FF2A2A")
AMBER = ("light", "#FFAA00")
GREEN = ("light", "#18E860")
WHITE = ("light", "#F0F8FF")
CONCRETE = ("concrete", "#9AA0A6")


def build():
    parts = []
    # Octagonal concrete pedestal, tall steel pole, and cantilevered mast arm
    parts.append(s3d.at(s3d.material(s3d.box("base_1", 480, 480, 260), *CONCRETE), x=-1400))
    parts.append(s3d.at(s3d.material(s3d.cylinder("mast_2", 180, 4740), *POLE), x=-1400, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("arm_3", 3200, 130, 130), *POLE), x=100, z=4620))
    parts.append(s3d.at(s3d.material(s3d.box("sig_box_4", 320, 260, 920), *HEAD), x=200, z=4240))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_5", 200, 36), *RED), x=200, y=-134, z=5000, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_6", 220, 120, 24), *TRIM), x=200, y=-180, z=5095))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_7", 200, 36), *AMBER), x=200, y=-134, z=4700, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_8", 220, 120, 24), *TRIM), x=200, y=-180, z=4795))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_9", 200, 36), *GREEN), x=200, y=-134, z=4400, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_10", 220, 120, 24), *TRIM), x=200, y=-180, z=4495))
    parts.append(s3d.at(s3d.material(s3d.box("sig_box_11", 320, 260, 920), *HEAD), x=1300, z=4240))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_12", 200, 36), *RED), x=1300, y=-134, z=5000, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_13", 220, 120, 24), *TRIM), x=1300, y=-180, z=5095))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_14", 200, 36), *AMBER), x=1300, y=-134, z=4700, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_15", 220, 120, 24), *TRIM), x=1300, y=-180, z=4795))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_16", 200, 36), *GREEN), x=1300, y=-134, z=4400, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_17", 220, 120, 24), *TRIM), x=1300, y=-180, z=4495))
    parts.append(s3d.at(s3d.material(s3d.box("arrow_box_18", 320, 260, 560), *HEAD), x=-120, z=4180))
    parts.append(s3d.at(s3d.material(s3d.cylinder("turn_amber_19", 190, 36), *AMBER), x=-120, y=-134, z=4580, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("turn_green_20", 190, 36), *GREEN), x=-120, y=-134, z=4320, rx=90))
    return s3d.assembly("traffic_signal_5aspect_turn", *parts)
