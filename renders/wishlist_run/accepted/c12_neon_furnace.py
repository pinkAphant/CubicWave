"""Rust C12 neon skin furnace seated at z=0: matte black with glowing cyan and magenta trim."""
import sand3d as s3d

BLACK = ("painted_metal", "#1a1c22")
CYAN = ("light", "#00f0ff")
MAGENTA = ("light", "#ff2a85")
STONE = ("concrete", "#3a3d45")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("stone_base", 900, 120), *STONE), z=0)
        parts.append(base)
        body = s3d.at(s3d.material(s3d.cylinder("furnace_body", 820, 900), *BLACK), z=120)
        parts.append(body)
        # glowing cyan band around the body
        band = s3d.at(s3d.material(s3d.cylinder("cyan_band", 840, 60), *CYAN), z=520)
        parts.append(band)
        # magenta trim ring at the top
        trim = s3d.at(s3d.material(s3d.cylinder("magenta_trim", 860, 50), *MAGENTA), z=970)
        parts.append(trim)
        # chimney flue
        flue = s3d.at(s3d.material(s3d.cylinder("chimney_flue", 300, 400), *BLACK), z=1020)
        parts.append(flue)
        flue_cap = s3d.at(s3d.material(s3d.cylinder("flue_cap", 360, 30), *MAGENTA), z=1420)
        parts.append(flue_cap)
        # arched firebox opening on the front (-Y)
        arch = s3d.at(s3d.box("firebox_arch", 300, 200, 340), y=-380, z=120)
        parts.append(s3d.material(arch, *BLACK))
        glow = s3d.at(s3d.box("firebox_glow", 220, 60, 260), y=-420, z=140)
        parts.append(s3d.material(glow, *CYAN))
    return s3d.assembly("c12_neon_furnace", *parts)
