"""Illuminated `plastic` (#20242a) VIP bottle glorifier stand seated at z=0 with `light` (#ffd24c) halo recess holding a `glass` (#2e5838) magnum bottle."""
import sand3d as s3d

DARK = ("plastic", "#20242A")
GOLD = ("brass", "#D8A84E")
LIGHT = ("light", "#FFD24C")
BOTTLE = ("glass", "#2E5838")
CAP = ("plastic", "#14161A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("glorifier_base", 240, 32), *DARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_gold_rim", 240, 12), *GOLD), z=32))
        parts.append(s3d.at(s3d.material(s3d.cylinder("halo_back_disc", 220, 16), *LIGHT), y=68, z=220, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("halo_outer_ring", 240, 20), *GOLD), y=74, z=220, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bottle_socket", 120, 48), *DARK), z=44))
        parts.append(s3d.at(s3d.material(s3d.cylinder("magnum_body", 110, 220), *BOTTLE), z=92))
        parts.append(s3d.at(s3d.material(s3d.cone("magnum_shoulder", 110, 56, d2=48), *BOTTLE), z=312))
        parts.append(s3d.at(s3d.material(s3d.cylinder("magnum_neck", 48, 42), *BOTTLE), z=368))
        parts.append(s3d.at(s3d.material(s3d.cylinder("magnum_cap", 52, 18), *CAP), z=410))
    return s3d.assembly("fx_vip_bottle_glorifier", *parts)
