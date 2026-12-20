"""Rust C12 gold skin large wood box seated at z=0."""
import sand3d as s3d

WOOD = ('oak', '#8a6842')
GOLD = ('brass', '#d4a843')
DARK = ('painted_metal', '#1c1d21')
STEEL = ('brushed_steel', '#aeb5bc')


def build():
    parts = []
    parts.append(s3d.material(s3d.box('chest_floor', 500, 550, 40), *WOOD))
    parts.append(s3d.at(s3d.material(s3d.box('chest_front', 500, 35, 460), *WOOD), y=-257, z=40))
    parts.append(s3d.at(s3d.material(s3d.box('chest_back', 500, 35, 460), *WOOD), y=257, z=40))
    parts.append(s3d.at(s3d.material(s3d.box('chest_side_l', 35, 480, 460), *WOOD), x=-232, z=40))
    parts.append(s3d.at(s3d.material(s3d.box('chest_side_r', 35, 480, 460), *WOOD), x=232, z=40))
    parts.append(s3d.at(s3d.material(s3d.box('chest_lid', 500, 550, 100), *WOOD), z=500))
    parts.append(s3d.at(s3d.material(s3d.box('chest_latch', 70, 30, 100), *GOLD), y=-280, z=450))
    parts.append(s3d.at(s3d.material(s3d.box('chest_handle_l', 30, 140, 35), *DARK), x=-255, z=280))
    parts.append(s3d.at(s3d.material(s3d.box('chest_handle_r', 30, 140, 35), *DARK), x=255, z=280))
    return s3d.assembly('c12_gold_large_wood_box', *parts)
