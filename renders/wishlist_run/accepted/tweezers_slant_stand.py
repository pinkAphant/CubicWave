"""38x38x108 mm slant-tip precision tweezers in a weighted slotted desktop block."""
import sand3d as s3d

STEEL = ("brushed_steel", "#9EA6B0")
PINK = ("painted_metal", "#C9426A")


def build():
    block = s3d.at(s3d.material(s3d.box("weighted_block", 38, 38, 24), *STEEL), z=0)
    slot = s3d.at(s3d.box("slot_tool", 12, 12, 16), z=10)
    block = s3d.cut(block, slot)

    # Tweezers standing upright in the slot (z=10..108)
    arm_l = s3d.at(s3d.material(s3d.box("tweezer_arm_l", 4, 10, 98), *PINK), x=-4, z=10)
    arm_r = s3d.at(s3d.material(s3d.box("tweezer_arm_r", 4, 10, 98), *PINK), x=4, z=10)
    bridge = s3d.at(s3d.material(s3d.box("tweezer_bridge", 12, 10, 10), *PINK), z=98)
    tip_l = s3d.at(s3d.material(s3d.box("tweezer_tip_l", 3, 8, 10), *STEEL), x=-2, z=0)
    tip_r = s3d.at(s3d.material(s3d.box("tweezer_tip_r", 3, 8, 10), *STEEL), x=2, z=0)

    return s3d.assembly("tweezers_slant_stand", block, arm_l, arm_r, bridge, tip_l, tip_r)
