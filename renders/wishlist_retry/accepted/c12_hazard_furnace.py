"""Rust C12 hazmat skin furnace seated at z=0: yellow and charcoal hazard-striped beehive smelting furnace with arched firebox, chimney flue, and stone base.

Envelope: 900 x 900 x 1450 mm.
"""
import sand3d as s3d

STONE = ("rock", "#6f6a63")
YELLOW = ("painted_metal", "#e5b822")
CHARCOAL = ("painted_metal", "#2a2d34")
EMBER = ("light", "#ff5a1f")
FLUE_DARK = ("steel", "#3a3f45")


def build():
    parts = []
    # Stone base slab 900 x 900 x 120 at z=0
    base = s3d.at(s3d.box("furnace_stone_base", 900, 900, 120), z=0)
    parts.append(s3d.material(base, *STONE))

    with s3d.facets(8):
        # Octagonal beehive drum 760 dia x 920 at z=120..1040
        drum = s3d.at(s3d.cylinder("furnace_beehive_drum", 760, 920), z=120)
        # Carve arched firebox opening on -Y front
        arch_cut = s3d.at(s3d.box("firebox_cut", 340, 300, 420), y=-330, z=180)
        arch_top = s3d.at(s3d.cylinder("firebox_arch_cut", 340, 300), y=-330, z=420, rx=90)
        drum = s3d.cut(drum, arch_cut, arch_top)
        parts.append(s3d.material(drum, *YELLOW))

        # Glowing ember mouth inside firebox
        ember = s3d.at(s3d.box("firebox_embers", 300, 120, 360), y=-220, z=180)
        parts.append(s3d.material(ember, *EMBER))

        # Charcoal hazard band ring around drum midsection
        band = s3d.at(s3d.cylinder("hazard_band", 790, 180), z=520)
        band_cut = s3d.at(s3d.box("band_firebox_cut", 360, 320, 200), y=-330, z=510)
        band = s3d.cut(band, band_cut)
        parts.append(s3d.material(band, *CHARCOAL))

        # Conical roof 860 dia x 240 at z=1040..1280
        roof = s3d.at(s3d.cone("furnace_roof", 860, 240, d2=240), z=1040)
        parts.append(s3d.material(roof, *CHARCOAL))

        # Chimney flue 240 x 240 x 170 at z=1280..1450
        flue = s3d.at(s3d.box("chimney_flue", 240, 240, 170), z=1280)
        flue_hole = s3d.at(s3d.box("flue_hole", 160, 160, 180), z=1275)
        flue = s3d.cut(flue, flue_hole)
        parts.append(s3d.material(flue, *FLUE_DARK))

    return s3d.assembly("c12_hazard_furnace", *parts)
