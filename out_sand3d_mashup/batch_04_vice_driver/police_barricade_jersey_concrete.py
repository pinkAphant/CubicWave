"""Heavy highway concrete Jersey roadblock barrier with reflectors (2400x620x840mm)."""
import sand3d as s3d

PRI = ("concrete", "#A2A8AE")
SEC = ("painted_metal", "#F4B400")
LIGHT = ("light", "#FF3B30")
STEEL = ("steel", "#2D323A")
RUBBER = ("rubber", "#1C1F24")
GLASS = ("glass", "#C8E0EC")


def build():
    parts = []
    # Heavy concrete highway Jersey barrier with reflective markers
    parts.append(s3d.material(s3d.box("base_flange_1", 2400, 620, 220), *PRI))
    parts.append(s3d.at(s3d.material(s3d.wedge("slope_body_2", 2400, 560, 620, top=200), *PRI), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("reflector_3", 160, 32, 90), *LIGHT), x=-840, y=-116, z=740))
    parts.append(s3d.at(s3d.material(s3d.box("reflector_4", 160, 32, 90), *LIGHT), y=-116, z=740))
    parts.append(s3d.at(s3d.material(s3d.box("reflector_5", 160, 32, 90), *LIGHT), x=840, y=-116, z=740))
    return s3d.assembly("police_barricade_jersey_concrete", *parts)
