"""Twin-pole overhead span gantry traffic signal frame (4200x520x4800mm)."""
import sand3d as s3d

HEAD = ("painted_metal", "#264653")
POLE = ("steel", "#ADB5BD")
TRIM = ("painted_metal", "#F4B400")
RED = ("light", "#FF2A2A")
AMBER = ("light", "#FFAA00")
GREEN = ("light", "#18E860")
WHITE = ("light", "#F0F8FF")
CONCRETE = ("concrete", "#9AA0A6")


def build():
    parts = []
    # Twin-pole overhead street gantry with dual suspended signals
    parts.append(s3d.at(s3d.material(s3d.box("foot_1", 480, 480, 240), *CONCRETE), x=-1900))
    parts.append(s3d.at(s3d.material(s3d.cylinder("pole_2", 160, 4360), *POLE), x=-1900, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("foot_3", 480, 480, 240), *CONCRETE), x=1900))
    parts.append(s3d.at(s3d.material(s3d.cylinder("pole_4", 160, 4360), *POLE), x=1900, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("beam_5", 4100, 160, 180), *POLE), z=4460))
    parts.append(s3d.at(s3d.material(s3d.box("sig_box_6", 320, 260, 920), *HEAD), x=-700, z=3620))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_7", 200, 36), *RED), x=-700, y=-134, z=4380, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_8", 220, 120, 24), *TRIM), x=-700, y=-180, z=4475))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_9", 200, 36), *AMBER), x=-700, y=-134, z=4080, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_10", 220, 120, 24), *TRIM), x=-700, y=-180, z=4175))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_11", 200, 36), *GREEN), x=-700, y=-134, z=3780, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_12", 220, 120, 24), *TRIM), x=-700, y=-180, z=3875))
    parts.append(s3d.at(s3d.material(s3d.box("sig_box_13", 320, 260, 920), *HEAD), x=700, z=3620))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_14", 200, 36), *RED), x=700, y=-134, z=4380, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_15", 220, 120, 24), *TRIM), x=700, y=-180, z=4475))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_16", 200, 36), *AMBER), x=700, y=-134, z=4080, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_17", 220, 120, 24), *TRIM), x=700, y=-180, z=4175))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_18", 200, 36), *GREEN), x=700, y=-134, z=3780, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_19", 220, 120, 24), *TRIM), x=700, y=-180, z=3875))
    return s3d.assembly("traffic_signal_gantry_span", *parts)
