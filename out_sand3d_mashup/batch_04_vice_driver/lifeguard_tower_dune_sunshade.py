"""High-stilted dune lookout platform with slatted sunshade canopy (2000x2000x3700mm)."""
import sand3d as s3d

PRI = ("pine", "#C89F72")
SEC = ("painted_metal", "#2A9D8F")
TRIM = ("painted_metal", "#F4F6F8")
ACC = ("plastic", "#E76F51")
WOOD = ("oak", "#8D623C")
GLASS = ("glass", "#D8EFF6")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Open stilted lifeguard rescue platform with shade canopy and ladder
    parts.append(s3d.at(s3d.material(s3d.box("stilt_1", 120, 120, 3200), *WOOD), x=-810, y=-810))
    parts.append(s3d.at(s3d.material(s3d.box("stilt_2", 120, 120, 3200), *WOOD), x=-810, y=810))
    parts.append(s3d.at(s3d.material(s3d.box("stilt_3", 120, 120, 3200), *WOOD), x=810, y=-810))
    parts.append(s3d.at(s3d.material(s3d.box("stilt_4", 120, 120, 3200), *WOOD), x=810, y=810))
    parts.append(s3d.at(s3d.material(s3d.box("deck_5", 1900, 1900, 120), *PRI), z=1750))
    parts.append(s3d.at(s3d.material(s3d.box("rail_b_6", 1900, 60, 70), *TRIM), y=870, z=2630))
    parts.append(s3d.at(s3d.material(s3d.box("rail_l_7", 60, 1900, 70), *TRIM), x=-870, z=2630))
    parts.append(s3d.at(s3d.material(s3d.box("rail_r_8", 60, 1900, 70), *TRIM), x=870, z=2630))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_9", 2140, 2140, 110), *SEC), z=3200, rx=8))
    parts.append(s3d.at(s3d.material(s3d.box("rung_10", 620, 48, 44), *TRIM), y=-990, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("rung_11", 620, 48, 44), *TRIM), y=-990, z=610))
    parts.append(s3d.at(s3d.material(s3d.box("rung_12", 620, 48, 44), *TRIM), y=-990, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("rung_13", 620, 48, 44), *TRIM), y=-990, z=1310))
    parts.append(s3d.at(s3d.material(s3d.box("rung_14", 620, 48, 44), *TRIM), y=-990, z=1660))
    parts.append(s3d.at(s3d.material(s3d.torus("buoy_15", 400, 72), *ACC), x=890, z=2270, ry=90))
    return s3d.assembly("lifeguard_tower_dune_sunshade", *parts)
