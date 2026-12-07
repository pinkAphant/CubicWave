"""Orange-and-white striped folding A-frame caution barricade with amber flasher (1400x720x1180mm)."""
import sand3d as s3d

PRI = ("painted_metal", "#FF6B1A")
SEC = ("painted_metal", "#F8F9FA")
LIGHT = ("light", "#FFAA00")
STEEL = ("steel", "#2D323A")
RUBBER = ("rubber", "#1C1F24")
GLASS = ("glass", "#C8E0EC")


def build():
    parts = []
    # Folding striped A-frame barricade with dual rails and amber flasher
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_1", 60, 50, 1040), *STEEL), x=-560, y=-170, z=8, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_2", 60, 50, 1040), *STEEL), x=-560, y=170, z=8, rx=-18))
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_3", 60, 50, 1040), *STEEL), x=560, y=-170, z=8, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_4", 60, 50, 1040), *STEEL), x=560, y=170, z=8, rx=-18))
    parts.append(s3d.at(s3d.material(s3d.box("rail_5", 1400, 44, 200), *PRI), y=-100, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_6", 160, 50, 200), *SEC), x=-420, y=-100, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_7", 160, 50, 200), *SEC), y=-100, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_8", 160, 50, 200), *SEC), x=420, y=-100, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("rail_9", 1400, 44, 200), *PRI), y=-100, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_10", 160, 50, 200), *SEC), x=-420, y=-100, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_11", 160, 50, 200), *SEC), y=-100, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_12", 160, 50, 200), *SEC), x=420, y=-100, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("battery_box_13", 180, 110, 150), *STEEL), y=-80, z=980))
    parts.append(s3d.at(s3d.material(s3d.cylinder("beacon_14", 150, 140), *LIGHT), y=-80, z=1130))
    return s3d.assembly("police_barricade_aframe_flasher", *parts)
