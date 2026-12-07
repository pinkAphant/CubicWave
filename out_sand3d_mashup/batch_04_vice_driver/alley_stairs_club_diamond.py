"""Bolted diamond-plate nightclub backdoor steel steps with neon rail (1440x1960x1640mm)."""
import sand3d as s3d

PRI = ("steel", "#262A32")
SEC = ("light", "#FF3898")
ACC = ("steel", "#C8D0D8")


def build():
    parts = []
    # Open-stringer exterior stair flight with treads, landing, columns, and handrails
    parts.append(s3d.at(s3d.material(s3d.box("tread_1", 1200, 250, 48), *PRI), y=-1000, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("tread_2", 1200, 250, 48), *PRI), y=-760, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("tread_3", 1200, 250, 48), *PRI), y=-520, z=600))
    parts.append(s3d.at(s3d.material(s3d.box("tread_4", 1200, 250, 48), *PRI), y=-280, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("tread_5", 1200, 250, 48), *PRI), y=-40, z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("tread_6", 1200, 250, 48), *PRI), y=200, z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("tread_7", 1200, 250, 48), *PRI), y=440, z=1400))
    parts.append(s3d.at(s3d.material(s3d.box("landing_8", 1280, 840, 90), *PRI), y=1040, z=1400))
    parts.append(s3d.at(s3d.material(s3d.box("col_9", 90, 90, 1400), *ACC), x=-600, y=1380))
    parts.append(s3d.at(s3d.material(s3d.box("col_f_10", 90, 90, 1400), *ACC), x=-600, y=700))
    parts.append(s3d.at(s3d.material(s3d.box("stringer_11", 56, 2040, 160), *ACC), x=-600, y=-160, z=740, rx=39))
    parts.append(s3d.at(s3d.material(s3d.cylinder("p_bot_12", 40, 960), *SEC), x=-600, y=-1000, z=200))
    parts.append(s3d.at(s3d.material(s3d.cylinder("p_top_13", 40, 960), *SEC), x=-600, y=1400, z=1400))
    parts.append(s3d.at(s3d.material(s3d.box("rail_14", 44, 2040, 44), *SEC), x=-600, y=-160, z=1660, rx=39))
    parts.append(s3d.at(s3d.material(s3d.box("col_15", 90, 90, 1400), *ACC), x=600, y=1380))
    parts.append(s3d.at(s3d.material(s3d.box("col_f_16", 90, 90, 1400), *ACC), x=600, y=700))
    parts.append(s3d.at(s3d.material(s3d.box("stringer_17", 56, 2040, 160), *ACC), x=600, y=-160, z=740, rx=39))
    parts.append(s3d.at(s3d.material(s3d.cylinder("p_bot_18", 40, 960), *SEC), x=600, y=-1000, z=200))
    parts.append(s3d.at(s3d.material(s3d.cylinder("p_top_19", 40, 960), *SEC), x=600, y=1400, z=1400))
    parts.append(s3d.at(s3d.material(s3d.box("rail_20", 44, 2040, 44), *SEC), x=600, y=-160, z=1660, rx=39))
    return s3d.assembly("alley_stairs_club_diamond", *parts)
