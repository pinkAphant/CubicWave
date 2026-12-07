"""Rooftop-access steel service stair with safety cage hoop (1100x2200x3000mm)."""
import sand3d as s3d

PRI = ("steel", "#3A4454")
SEC = ("painted_metal", "#F4B400")
ACC = ("steel", "#8D99AE")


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
    parts.append(s3d.at(s3d.material(s3d.box("tread_8", 1200, 250, 48), *PRI), y=680, z=1600))
    parts.append(s3d.at(s3d.material(s3d.box("tread_9", 1200, 250, 48), *PRI), y=920, z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("landing_10", 1280, 840, 90), *PRI), y=1520, z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("col_11", 90, 90, 1800), *ACC), x=-600, y=1860))
    parts.append(s3d.at(s3d.material(s3d.box("col_f_12", 90, 90, 1800), *ACC), x=-600, y=1180))
    parts.append(s3d.at(s3d.material(s3d.box("stringer_13", 56, 2520, 160), *ACC), x=-600, y=80, z=940, rx=39))
    parts.append(s3d.at(s3d.material(s3d.cylinder("p_bot_14", 40, 960), *SEC), x=-600, y=-1000, z=200))
    parts.append(s3d.at(s3d.material(s3d.cylinder("p_top_15", 40, 960), *SEC), x=-600, y=1880, z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("rail_16", 44, 2520, 44), *SEC), x=-600, y=80, z=1860, rx=39))
    parts.append(s3d.at(s3d.material(s3d.box("col_17", 90, 90, 1800), *ACC), x=600, y=1860))
    parts.append(s3d.at(s3d.material(s3d.box("col_f_18", 90, 90, 1800), *ACC), x=600, y=1180))
    parts.append(s3d.at(s3d.material(s3d.box("stringer_19", 56, 2520, 160), *ACC), x=600, y=80, z=940, rx=39))
    parts.append(s3d.at(s3d.material(s3d.cylinder("p_bot_20", 40, 960), *SEC), x=600, y=-1000, z=200))
    parts.append(s3d.at(s3d.material(s3d.cylinder("p_top_21", 40, 960), *SEC), x=600, y=1880, z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("rail_22", 44, 2520, 44), *SEC), x=600, y=80, z=1860, rx=39))
    parts.append(s3d.at(s3d.material(s3d.torus("safety_hoop_23", 880, 34), *SEC), y=1520, z=2040))
    parts.append(s3d.at(s3d.material(s3d.torus("safety_hoop_24", 880, 34), *SEC), y=1520, z=2460))
    parts.append(s3d.at(s3d.material(s3d.torus("safety_hoop_25", 880, 34), *SEC), y=1520, z=2880))
    return s3d.assembly("alley_stairs_rooftop_caged", *parts)
