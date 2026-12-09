"""Rust C12 toxic skin furnace seated at z=0: acid green and corroded iron beehive smelting furnace with arched firebox, chimney flue, and stone base."""
import sand3d as s3d

IRON = ("steel", "#4A4E52")
GREEN = ("painted_metal", "#65C728")
STONE = ("concrete", "#7A7C7E")
EMBER = ("light", "#FF6B1A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("stone_base", 900, 180), *STONE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_body", 820, 760), *IRON), z=180))
        parts.append(s3d.at(s3d.material(s3d.cone("furnace_cone", 820, 320, d2=260), *GREEN), z=940))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chimney_flue", 260, 190), *IRON), z=1260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flue_cap", 320, 40), *GREEN), z=1410))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_arch", 360, 120, 360), *EMBER), y=-390, z=220))
    return s3d.assembly("c12_toxic_furnace", *parts)
