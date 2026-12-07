"""Rooftop air-handler with insulated galvanized supply and return ducts (2300x1420x1360mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#B0B8C0")
DARK = ("steel", "#3A4048")
ACC = ("aluminium", "#8D969E")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    # Commercial rooftop HVAC package unit with fans, louvers, and curb
    parts.append(s3d.material(s3d.box("curb_1", 2020, 1140, 140), *DARK))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_2", 2100, 1220, 1000), *BODY), z=140))
    parts.append(s3d.at(s3d.material(s3d.cylinder("fan_shroud_3", 620, 180), *DARK), x=-630, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("blade1_4", 540, 64, 24), *ACC), x=-630, z=1230))
    parts.append(s3d.at(s3d.material(s3d.box("blade2_5", 64, 540, 24), *ACC), x=-630, z=1230))
    parts.append(s3d.at(s3d.material(s3d.cylinder("fan_shroud_6", 620, 180), *DARK), x=630, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("blade1_7", 540, 64, 24), *ACC), x=630, z=1230))
    parts.append(s3d.at(s3d.material(s3d.box("blade2_8", 64, 540, 24), *ACC), x=630, z=1230))
    parts.append(s3d.at(s3d.material(s3d.box("louver_9", 1860, 24, 44), *DARK), y=-616, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("louver_10", 1860, 24, 44), *DARK), y=-616, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("louver_11", 1860, 24, 44), *DARK), y=-616, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("louver_12", 1860, 24, 44), *DARK), y=-616, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("supply_duct_13", 520, 620, 560), *ACC), x=1290, y=-180, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("return_duct_14", 520, 480, 480), *ACC), x=1290, y=320, z=320))
    return s3d.assembly("rooftop_ac_ducted_handler", *parts)
