"""Compact beach-access lifeguard rescue platform with megaphones (1800x1800x3200mm)."""
import sand3d as s3d

PRI = ("pine", "#F4A261")
SEC = ("painted_metal", "#264653")
TRIM = ("painted_metal", "#F8F9FA")
ACC = ("plastic", "#E63946")
WOOD = ("oak", "#8D623C")
GLASS = ("glass", "#D8EFF6")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Open stilted lifeguard rescue platform with shade canopy and ladder
    parts.append(s3d.at(s3d.material(s3d.box("stilt_1", 120, 120, 2900), *WOOD), x=-710, y=-710))
    parts.append(s3d.at(s3d.material(s3d.box("stilt_2", 120, 120, 2900), *WOOD), x=-710, y=710))
    parts.append(s3d.at(s3d.material(s3d.box("stilt_3", 120, 120, 2900), *WOOD), x=710, y=-710))
    parts.append(s3d.at(s3d.material(s3d.box("stilt_4", 120, 120, 2900), *WOOD), x=710, y=710))
    parts.append(s3d.at(s3d.material(s3d.box("deck_5", 1700, 1700, 120), *PRI), z=1450))
    parts.append(s3d.at(s3d.material(s3d.box("rail_b_6", 1700, 60, 70), *TRIM), y=770, z=2330))
    parts.append(s3d.at(s3d.material(s3d.box("rail_l_7", 60, 1700, 70), *TRIM), x=-770, z=2330))
    parts.append(s3d.at(s3d.material(s3d.box("rail_r_8", 60, 1700, 70), *TRIM), x=770, z=2330))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_9", 1940, 1940, 110), *SEC), z=2900, rx=8))
    parts.append(s3d.at(s3d.material(s3d.box("rung_10", 620, 48, 44), *TRIM), y=-890, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("rung_11", 620, 48, 44), *TRIM), y=-890, z=550))
    parts.append(s3d.at(s3d.material(s3d.box("rung_12", 620, 48, 44), *TRIM), y=-890, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("rung_13", 620, 48, 44), *TRIM), y=-890, z=1130))
    parts.append(s3d.at(s3d.material(s3d.box("rung_14", 620, 48, 44), *TRIM), y=-890, z=1420))
    parts.append(s3d.at(s3d.material(s3d.torus("buoy_15", 400, 72), *ACC), x=790, z=1970, ry=90))
    return s3d.assembly("lifeguard_tower_compact_rescue", *parts)
