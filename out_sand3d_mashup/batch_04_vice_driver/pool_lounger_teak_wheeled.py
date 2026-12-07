"""Slatted teak-wood yacht-club sunbed with rear rolling wheels (760x2020x840mm)."""
import sand3d as s3d

FRAME = ("oak", "#9C6644")
PAD = ("plastic", "#F8F9FA")
ACC = ("painted_metal", "#343A40")
RUBBER = ("rubber", "#22262C")


def build():
    parts = []
    # Poolside chaise lounger frame, legs, reclining backrest, and cushion/slats
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_1", 42, 42, 320), *FRAME), x=-320, y=-760))
    parts.append(s3d.at(s3d.material(s3d.box("leg_m_2", 42, 42, 320), *FRAME), x=-320, y=120))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_3", 180, 44), *RUBBER), x=-320, y=760, z=90, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("side_rail_4", 44, 1920, 48), *FRAME), x=-320, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_5", 42, 42, 320), *FRAME), x=320, y=-760))
    parts.append(s3d.at(s3d.material(s3d.box("leg_m_6", 42, 42, 320), *FRAME), x=320, y=120))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_7", 180, 44), *RUBBER), x=320, y=760, z=90, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("side_rail_8", 44, 1920, 48), *FRAME), x=320, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("seat_deck_9", 660, 1260, 64), *PAD), y=-320, z=330))
    parts.append(s3d.at(s3d.material(s3d.box("backrest_10", 660, 680, 64), *PAD), y=580, z=520, rx=-38))
    parts.append(s3d.at(s3d.material(s3d.box("head_pillow_11", 420, 160, 74), *ACC), y=760, z=720, rx=-38))
    return s3d.assembly("pool_lounger_teak_wheeled", *parts)
