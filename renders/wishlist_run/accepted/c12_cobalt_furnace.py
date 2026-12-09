"""Rust C12 cobalt skin furnace seated at z=0: cobalt blue (#1e4fa3) and brushed steel (#8a929a) beehive smelting furnace with arched firebox, chimney flue, and stone base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COBALT = ("painted_metal", "#1E4FA3")
STEEL = ("brushed_steel", "#8A929A")
STONE = ("concrete", "#6E6E68")
EMBER = ("light", "#FF6A28")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("stone_base", 900, 120), *STONE))
        parts.append(s3d.at(s3d.material(s3d.dome("beehive_shell", 820, 760), *COBALT), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flue_pipe", 220, 570), *STEEL), z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flue_cap", 300, 40), *STEEL), z=1410))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_arch", 360, 120, 420), *STONE), y=-380, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_embers", 260, 40, 260), *EMBER), y=-420, z=160))
    return s3d.assembly("c12_cobalt_furnace", *parts)
