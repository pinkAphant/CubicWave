"""Classic VCPD/NYPD blue-and-white wooden sawhorse police barricade (2200x680x1060mm)."""
import sand3d as s3d

PRI = ("painted_metal", "#1D4E89")
SEC = ("painted_metal", "#F4F6F8")
LIGHT = ("light", "#FFAA00")
STEEL = ("steel", "#2D323A")
RUBBER = ("rubber", "#1C1F24")
GLASS = ("glass", "#C8E0EC")


def build():
    parts = []
    # Classic police sawhorse barricade with A-frame legs and striped plank
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_1", 80, 70, 1020), *SEC), x=-860, y=-150, z=10, rx=16))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_2", 80, 70, 1020), *SEC), x=-860, y=150, z=10, rx=-16))
    parts.append(s3d.at(s3d.material(s3d.box("tie_3", 70, 520, 70), *SEC), x=-860, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_4", 80, 70, 1020), *SEC), x=860, y=-150, z=10, rx=16))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_5", 80, 70, 1020), *SEC), x=860, y=150, z=10, rx=-16))
    parts.append(s3d.at(s3d.material(s3d.box("tie_6", 70, 520, 70), *SEC), x=860, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("top_plank_7", 2200, 60, 260), *PRI), z=780))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_8", 220, 68, 260), *SEC), x=-700, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_9", 220, 68, 260), *SEC), z=780))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_10", 220, 68, 260), *SEC), x=700, z=780))
    parts.append(s3d.at(s3d.material(s3d.cylinder("flasher_11", 130, 110), *LIGHT), z=1040))
    return s3d.assembly("police_barricade_sawhorse_blue", *parts)
