"""Interlocking galvanized steel crowd-control bike-rack barrier (2300x520x1100mm)."""
import sand3d as s3d

PRI = ("painted_metal", "#B8C2CC")
SEC = ("painted_metal", "#6C757D")
LIGHT = ("light", "#F4B400")
STEEL = ("steel", "#2D323A")
RUBBER = ("rubber", "#1C1F24")
GLASS = ("glass", "#C8E0EC")


def build():
    parts = []
    # Galvanized steel interlocking crowd-control bike-rack barrier
    parts.append(s3d.at(s3d.material(s3d.box("foot_1", 60, 520, 40), *PRI), x=-940))
    parts.append(s3d.at(s3d.material(s3d.cylinder("end_post_2", 44, 1060), *PRI), x=-940, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("foot_3", 60, 520, 40), *PRI), x=940))
    parts.append(s3d.at(s3d.material(s3d.cylinder("end_post_4", 44, 1060), *PRI), x=940, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_5", 2240, 44, 44), *PRI), z=1056))
    parts.append(s3d.at(s3d.material(s3d.box("bot_rail_6", 2240, 44, 44), *PRI), z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("picket_7", 26, 840), *PRI), x=-900, z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("picket_8", 26, 840), *PRI), x=-720, z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("picket_9", 26, 840), *PRI), x=-540, z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("picket_10", 26, 840), *PRI), x=-360, z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("picket_11", 26, 840), *PRI), x=-180, z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("picket_12", 26, 840), *PRI), z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("picket_13", 26, 840), *PRI), x=180, z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("picket_14", 26, 840), *PRI), x=360, z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("picket_15", 26, 840), *PRI), x=540, z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("picket_16", 26, 840), *PRI), x=720, z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("picket_17", 26, 840), *PRI), x=900, z=220))
    return s3d.assembly("police_barricade_crowd_steel", *parts)
