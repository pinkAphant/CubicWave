"""Classic Rust small conical stone furnace with glowing hearth and chimney 860x860x1340 mm."""
import sand3d as s3d

STONE = ("rock", "#6E6D6A")
MORTAR = ("concrete", "#8B877E")
EMBER = ("light", "#FF5E1A")
ASH = ("soil", "#383430")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_plinth", 860, 160), *STONE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("lower_cone", 820, 560, d2=520), *STONE), z=150))
        parts.append(s3d.at(s3d.material(s3d.cone("upper_neck", 520, 340, d2=280), *MORTAR), z=700))
        parts.append(s3d.at(s3d.material(s3d.tube("chimney_rim", 300, 210, 300), *STONE), z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("hearth_mouth", 320, 220, 240), *ASH), y=-340, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("glowing_coals", 260, 180, 90), *EMBER), y=-360, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("mouth_lintel", 380, 140, 70), *STONE), y=-350, z=360))
    return s3d.assembly("furnace_stone_small", *parts)
