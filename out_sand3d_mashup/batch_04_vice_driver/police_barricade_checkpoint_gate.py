"""Wheeled retractable red-and-white police checkpoint arm gate (2600x600x1240mm)."""
import sand3d as s3d

PRI = ("painted_metal", "#D62828")
SEC = ("painted_metal", "#F4F6F8")
LIGHT = ("light", "#FFAA00")
STEEL = ("steel", "#2D323A")
RUBBER = ("rubber", "#1C1F24")
GLASS = ("glass", "#C8E0EC")


def build():
    parts = []
    # Wheeled police checkpoint gate with counterweight pedestal and striped arm
    parts.append(s3d.at(s3d.material(s3d.box("ped_base_1", 580, 580, 80), *STEEL), x=-960))
    parts.append(s3d.at(s3d.material(s3d.box("ped_cab_2", 420, 420, 960), *PRI), x=-960, z=80))
    parts.append(s3d.at(s3d.material(s3d.cylinder("beacon_3", 160, 140), *LIGHT), x=-960, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("gate_arm_4", 2200, 50, 110), *SEC), x=180, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("arm_stripe_5", 220, 56, 110), *PRI), x=-520, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("arm_stripe_6", 220, 56, 110), *PRI), x=-40, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("arm_stripe_7", 220, 56, 110), *PRI), x=440, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("arm_stripe_8", 220, 56, 110), *PRI), x=920, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("rest_post_9", 90, 90, 840), *STEEL), x=1220))
    return s3d.assembly("police_barricade_checkpoint_gate", *parts)
