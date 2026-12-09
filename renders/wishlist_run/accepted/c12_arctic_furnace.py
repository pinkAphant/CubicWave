"""Rust C12 arctic skin furnace seated at z=0: frost white (#dce4ec) and ice blue (#5fa8d3) beehive smelting furnace with arched firebox, chimney flue, and stone base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

FROST = ("painted_metal", "#DCE4EC")
ICE = ("painted_metal", "#5FA8D3")
STONE = ("concrete", "#7A828A")
EMBER = ("light", "#FF6B1A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("stone_base", 900, 120), *STONE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_body", 820, 760), *FROST), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_crown", 860, 120), *ICE), z=880))
        parts.append(s3d.at(s3d.material(s3d.dome("furnace_dome", 820, 320), *ICE), z=1000))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chimney_flue", 220, 260), *STONE), z=1190))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_arch", 360, 120, 360), *STONE), y=-380, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_embers", 260, 40, 220), *EMBER), y=-420, z=140))
    return s3d.assembly("c12_arctic_furnace", *parts)
