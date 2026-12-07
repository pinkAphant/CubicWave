"""Classic white-strapped aluminium Miami resort chaise lounger (720x1960x880mm)."""
import sand3d as s3d

FRAME = ("aluminium", "#F4F6F8")
PAD = ("plastic", "#48C4C8")
ACC = ("painted_metal", "#D0D6DC")
RUBBER = ("rubber", "#22262C")


def build():
    parts = []
    # Poolside chaise lounger frame, legs, reclining backrest, and cushion/slats
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_1", 42, 42, 320), *FRAME), x=-320, y=-760))
    parts.append(s3d.at(s3d.material(s3d.box("leg_m_2", 42, 42, 320), *FRAME), x=-320, y=120))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_3", 42, 42, 320), *FRAME), x=-320, y=760))
    parts.append(s3d.at(s3d.material(s3d.box("side_rail_4", 44, 1920, 48), *FRAME), x=-320, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("arm_5", 48, 560, 36), *FRAME), x=-320, y=60, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("arm_post_6", 36, 36, 200), *FRAME), x=-320, y=-160, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_7", 42, 42, 320), *FRAME), x=320, y=-760))
    parts.append(s3d.at(s3d.material(s3d.box("leg_m_8", 42, 42, 320), *FRAME), x=320, y=120))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_9", 42, 42, 320), *FRAME), x=320, y=760))
    parts.append(s3d.at(s3d.material(s3d.box("side_rail_10", 44, 1920, 48), *FRAME), x=320, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("arm_11", 48, 560, 36), *FRAME), x=320, y=60, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("arm_post_12", 36, 36, 200), *FRAME), x=320, y=-160, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("seat_deck_13", 660, 1260, 64), *PAD), y=-320, z=330))
    parts.append(s3d.at(s3d.material(s3d.box("backrest_14", 660, 680, 64), *PAD), y=580, z=520, rx=-38))
    parts.append(s3d.at(s3d.material(s3d.box("head_pillow_15", 420, 160, 74), *ACC), y=760, z=720, rx=-38))
    return s3d.assembly("pool_lounger_white_strapped", *parts)
