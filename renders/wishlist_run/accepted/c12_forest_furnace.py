"""Rust C12 forest skin furnace seated at z=0: olive drab (#4b5d36) and dark oak (#5c3a21) beehive smelting furnace with arched firebox, chimney flue, and stone base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4B5D36")
OAK = ("oak", "#5C3A21")
STONE = ("rock", "#6E6A62")
EMBER = ("light", "#FF5A1F")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stone_base", 900, 120), *STONE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("beehive_body", 820, 760), *OLIVE), z=120))
        parts.append(s3d.at(s3d.material(s3d.dome("beehive_dome", 820, 320), *OLIVE), z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chimney_flue", 220, 250), *STONE), z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_arch", 360, 120, 360), *OAK), y=-380, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_embers", 260, 40, 220), *EMBER), y=-420, z=140))
    return s3d.assembly("c12_forest_furnace", *parts)
