"""Poolside chaise lounger with integrated side drink-table and umbrella (1280x1960x2240mm)."""
import sand3d as s3d

FRAME = ("aluminium", "#F4F6F8")
PAD = ("plastic", "#FFE45E")
ACC = ("painted_metal", "#38B6FF")
RUBBER = ("rubber", "#22262C")


def build():
    parts = []
    # Poolside chaise lounger frame, legs, reclining backrest, and cushion/slats
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_1", 42, 42, 320), *FRAME), x=-320, y=-760))
    parts.append(s3d.at(s3d.material(s3d.box("leg_m_2", 42, 42, 320), *FRAME), x=-320, y=120))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_3", 42, 42, 320), *FRAME), x=-320, y=760))
    parts.append(s3d.at(s3d.material(s3d.box("side_rail_4", 44, 1920, 48), *FRAME), x=-320, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_5", 42, 42, 320), *FRAME), x=320, y=-760))
    parts.append(s3d.at(s3d.material(s3d.box("leg_m_6", 42, 42, 320), *FRAME), x=320, y=120))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_7", 42, 42, 320), *FRAME), x=320, y=760))
    parts.append(s3d.at(s3d.material(s3d.box("side_rail_8", 44, 1920, 48), *FRAME), x=320, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("seat_deck_9", 660, 1260, 64), *PAD), y=-320, z=330))
    parts.append(s3d.at(s3d.material(s3d.box("backrest_10", 660, 680, 64), *PAD), y=580, z=520, rx=-38))
    parts.append(s3d.at(s3d.material(s3d.box("head_pillow_11", 420, 160, 74), *ACC), y=760, z=720, rx=-38))
    # Attached poolside drink table and shade umbrella
    parts.append(s3d.at(s3d.material(s3d.cylinder("tbl_base_12", 340, 36), *FRAME), x=620, y=100))
    parts.append(s3d.at(s3d.material(s3d.cylinder("tbl_leg_13", 56, 460), *FRAME), x=620, y=100, z=36))
    parts.append(s3d.at(s3d.material(s3d.cylinder("tbl_top_14", 480, 34), *FRAME), x=620, y=100, z=496))
    parts.append(s3d.at(s3d.material(s3d.cylinder("umb_pole_15", 44, 1740), *FRAME), x=620, y=100, z=500))
    parts.append(s3d.at(s3d.material(s3d.cone("umbrella_16", 1680, 280, d2=120), *ACC), x=620, y=100, z=1980))
    return s3d.assembly("pool_lounger_table_umbrella", *parts)
