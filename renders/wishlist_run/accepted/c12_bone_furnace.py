"""Rust C12 bone skin furnace seated at z=0: bleached bone and dried leather beehive smelting furnace with arched firebox, chimney flue, and stone base."""
import sand3d as s3d

BONE = ("ceramic", "#D9D2C5")
LEATHER = ("leather", "#5A3825")
STONE = ("concrete", "#7A7468")
EMBER = ("light", "#FF5A1F")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stone_base", 900, 120), *STONE), z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("bone_beehive", 820, 920), *BONE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("leather_band", 840, 90), *LEATHER), z=520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chimney_flue", 220, 420), *LEATHER), z=980))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flue_cap", 280, 50), *BONE), z=1400))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_arch", 340, 220, 360), *LEATHER), y=-370, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("ember_glow", 240, 30, 220), *EMBER), y=-465, z=150))
    return s3d.assembly("c12_bone_furnace", *parts)
