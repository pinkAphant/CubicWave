"""Triple-fan hotel rooftop cooling-tower module with catwalk rail (2800x1320x1640mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#889098")
DARK = ("steel", "#2B3038")
ACC = ("aluminium", "#F4B400")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    # Commercial rooftop HVAC package unit with fans, louvers, and curb
    parts.append(s3d.material(s3d.box("curb_1", 2720, 1140, 140), *DARK))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_2", 2800, 1220, 1240), *BODY), z=140))
    parts.append(s3d.at(s3d.material(s3d.cylinder("fan_shroud_3", 620, 180), *DARK), x=-840, z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("blade1_4", 540, 64, 24), *ACC), x=-840, z=1470))
    parts.append(s3d.at(s3d.material(s3d.box("blade2_5", 64, 540, 24), *ACC), x=-840, z=1470))
    parts.append(s3d.at(s3d.material(s3d.cylinder("fan_shroud_6", 620, 180), *DARK), z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("blade1_7", 540, 64, 24), *ACC), z=1470))
    parts.append(s3d.at(s3d.material(s3d.box("blade2_8", 64, 540, 24), *ACC), z=1470))
    parts.append(s3d.at(s3d.material(s3d.cylinder("fan_shroud_9", 620, 180), *DARK), x=840, z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("blade1_10", 540, 64, 24), *ACC), x=840, z=1470))
    parts.append(s3d.at(s3d.material(s3d.box("blade2_11", 64, 540, 24), *ACC), x=840, z=1470))
    parts.append(s3d.at(s3d.material(s3d.box("louver_12", 2560, 24, 44), *DARK), y=-616, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("louver_13", 2560, 24, 44), *DARK), y=-616, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("louver_14", 2560, 24, 44), *DARK), y=-616, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("louver_15", 2560, 24, 44), *DARK), y=-616, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("safety_rail_16", 2880, 50, 50), *ACC), y=-640, z=1620))
    return s3d.assembly("rooftop_ac_hotel_tower", *parts)
