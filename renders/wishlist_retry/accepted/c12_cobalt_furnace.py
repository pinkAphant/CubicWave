"""Rust C12 cobalt skin furnace seated at z=0."""
import sand3d as s3d

COBALT = ("painted_metal", "#1E4FA3")
STEEL = ("brushed_steel", "#8A929A")
STONE = ("concrete", "#75736B")
EMBER = ("light", "#FF5A24")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_base", 900, 180), *STONE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_beehive", 820, 820), *COBALT), z=180))
        parts.append(s3d.at(s3d.material(s3d.cone("furnace_roof", 900, 260, d2=220), *STEEL), z=1000))
        parts.append(s3d.at(s3d.material(s3d.tube("furnace_flue", 220, 160, 190), *STEEL), z=1260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_embers", 240, 20), *EMBER), y=-390, z=300, rx=90))
    return s3d.assembly("c12_cobalt_furnace", *parts)
