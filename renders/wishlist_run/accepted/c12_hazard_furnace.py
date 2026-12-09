"""Rust C12 hazmat skin furnace seated at z=0: yellow and charcoal hazard-striped beehive smelting furnace with arched firebox, chimney flue, and stone base.

Envelope: 900 x 900 x 1450 mm.
"""
import sand3d as s3d

STONE = ("rock", "#6f6a63")
YELLOW = ("painted_metal", "#e5b822")
CHARCOAL = ("painted_metal", "#2a2d34")
EMBER = ("light", "#ff5a1f")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("furnace_stone_base", 900, 220), *STONE), z=0)
        parts.append(base)
        # Octagonal beehive drum: two stacked rings, lower charcoal, upper yellow.
        ring_lo = s3d.at(s3d.material(s3d.cylinder("hive_lower_ring", 820, 420), *CHARCOAL), z=220)
        ring_hi = s3d.at(s3d.material(s3d.cylinder("hive_upper_ring", 760, 420), *YELLOW), z=640)
        parts.extend([ring_lo, ring_hi])
        # Hazard stripe band around the drum waist.
        band = s3d.at(s3d.material(s3d.cylinder("hazard_stripe_band", 800, 120), *CHARCOAL), z=580)
        parts.append(band)
        # Conical beehive roof.
        roof = s3d.at(s3d.material(s3d.cone("hive_roof_cone", 780, 260, d2=120), *CHARCOAL), z=1060)
        parts.append(roof)
        # Chimney flue rising to z=1450.
        flue = s3d.at(s3d.material(s3d.cylinder("chimney_flue", 220, 130), *CHARCOAL), z=1320)
        parts.append(flue)
        # Arched firebox mouth: dark recessed arch plate plus glowing ember bed.
        arch = s3d.at(s3d.material(s3d.box("firebox_arch", 340, 60, 300), *CHARCOAL), y=-390, z=220)
        parts.append(arch)
        arch_top = s3d.at(s3d.material(s3d.box("firebox_arch_lintel", 380, 70, 90), *STONE), y=-390, z=520)
        parts.append(arch_top)
        embers = s3d.at(s3d.material(s3d.box("firebox_embers", 260, 40, 120), *EMBER), y=-400, z=240)
        parts.append(embers)
    return s3d.assembly("c12_hazard_furnace", *parts)
