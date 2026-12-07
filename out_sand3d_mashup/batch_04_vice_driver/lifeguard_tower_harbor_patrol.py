"""Twin-deck harbor patrol lifeguard tower with flagpole (2800x2600x4600mm)."""
import sand3d as s3d

PRI = ("pine", "#EDF2F4")
SEC = ("painted_metal", "#E63946")
TRIM = ("painted_metal", "#1D3557")
ACC = ("plastic", "#FFB703")
WOOD = ("oak", "#8D623C")
GLASS = ("glass", "#D8EFF6")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Classic stilted beach lifeguard cabin with deck, railing, roof, and ladder
    parts.append(s3d.at(s3d.material(s3d.box("stilt_1", 140, 140, 1620), *WOOD), x=-880, y=-780))
    parts.append(s3d.at(s3d.material(s3d.box("stilt_2", 140, 140, 1620), *WOOD), x=-880, y=780))
    parts.append(s3d.at(s3d.material(s3d.box("stilt_3", 140, 140, 1620), *WOOD), x=880, y=-780))
    parts.append(s3d.at(s3d.material(s3d.box("stilt_4", 140, 140, 1620), *WOOD), x=880, y=780))
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace_5", 1900, 90, 90), *WOOD), y=780, z=780, ry=28))
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace2_6", 1900, 90, 90), *WOOD), y=-780, z=780, ry=-28))
    parts.append(s3d.at(s3d.material(s3d.box("deck_floor_7", 2400, 2300, 140), *WOOD), z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("cabin_base_8", 1640, 1520, 960), *PRI), y=180, z=1760))
    parts.append(s3d.at(s3d.material(s3d.box("cabin_stripe_9", 1670, 1550, 180), *SEC), y=180, z=2160))
    parts.append(s3d.at(s3d.material(s3d.box("cabin_glass_10", 1560, 1440, 760), *GLASS), y=180, z=2720))
    parts.append(s3d.at(s3d.material(s3d.box("mullion_11", 90, 90, 780), *TRIM), x=-770, y=-530, z=2720))
    parts.append(s3d.at(s3d.material(s3d.box("mullion_12", 90, 90, 780), *TRIM), x=-770, y=890, z=2720))
    parts.append(s3d.at(s3d.material(s3d.box("mullion_13", 90, 90, 780), *TRIM), x=770, y=-530, z=2720))
    parts.append(s3d.at(s3d.material(s3d.box("mullion_14", 90, 90, 780), *TRIM), x=770, y=890, z=2720))
    parts.append(s3d.at(s3d.material(s3d.box("roof_eave_15", 2560, 2420, 120), *TRIM), y=120, z=3500))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_peak_16", 2520, 2380, 420, top=220), *SEC), y=120, z=3620))
    parts.append(s3d.at(s3d.material(s3d.box("lad_rail_17", 60, 70, 1820), *TRIM), x=-320, y=-1180, z=9, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("lad_rail_18", 60, 70, 1820), *TRIM), x=320, y=-1180, z=9, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("lad_step_19", 620, 60, 40), *TRIM), y=-1340, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("lad_step_20", 620, 60, 40), *TRIM), y=-1275, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("lad_step_21", 620, 60, 40), *TRIM), y=-1210, z=740))
    parts.append(s3d.at(s3d.material(s3d.box("lad_step_22", 620, 60, 40), *TRIM), y=-1145, z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("lad_step_23", 620, 60, 40), *TRIM), y=-1080, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("lad_step_24", 620, 60, 40), *TRIM), y=-1015, z=1520))
    parts.append(s3d.at(s3d.material(s3d.torus("lifebuoy_25", 420, 76), *ACC), x=-640, y=-600, z=2240, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("flagpole_26", 44, 1100), *STEEL), x=960, y=-920, z=3500))
    parts.append(s3d.at(s3d.material(s3d.box("flag_27", 480, 18, 260), *ACC), x=1200, y=-920, z=4300))
    return s3d.assembly("lifeguard_tower_harbor_patrol", *parts)
