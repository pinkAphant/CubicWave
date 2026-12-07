"""Large outdoor stone smelting furnace with stepped base and tall stack 1720x1720x2950 mm."""
import sand3d as s3d

STONE = ("rock", "#666562")
DARK = ("rock", "#4E4D4A")
EMBER = ("light", "#FF681C")
BAND = ("steel", "#3D4044")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("step_1", 1720, 260), *DARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("body_lower", 1580, 1080, d2=1060), *STONE), z=250))
        parts.append(s3d.at(s3d.material(s3d.cone("body_upper", 1060, 820, d2=620), *STONE), z=1320))
        parts.append(s3d.at(s3d.material(s3d.tube("stack_top", 620, 460, 820), *DARK), z=2130))
        parts.append(s3d.at(s3d.material(s3d.torus("iron_hoop_1", 1320, 48), *BAND), z=760))
        parts.append(s3d.at(s3d.material(s3d.torus("iron_hoop_2", 920, 44), *BAND), z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("arch_mouth", 560, 380, 520), *DARK), y=-680, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("furnace_fire", 440, 300, 220), *EMBER), y=-740, z=260))
    return s3d.assembly("furnace_large_stone", *parts)
