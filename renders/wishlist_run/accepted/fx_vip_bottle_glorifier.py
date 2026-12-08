"""Illuminated `plastic` (#20242a) VIP bottle glorifier stand seated at z=0 with `light` (#ffd24c) halo recess holding a `glass` (#2e5838) magnum bottle."""
import sand3d as s3d

STAND = ("plastic", "#20242a")
GOLD = ("brass", "#d8a84e")
LIGHT = ("light", "#ffd24c")
BOTTLE = ("glass", "#2e5838")
CAP = ("plastic", "#14161a")


def build():
    parts = []
    # Stepped base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("stand_base", 240, 180, 24), *STAND), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_step", 200, 150, 16), *STAND), z=24))
    # Twin side columns supporting the overhead halo arch
    parts.append(s3d.at(s3d.material(s3d.box("stand_col_l", 28, 28, 220), *STAND), x=-96, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("stand_col_r", 28, 28, 220), *STAND), x=96, z=40))
    # Overhead halo arch
    parts.append(s3d.at(s3d.material(s3d.box("halo_arch", 220, 32, 24), *STAND), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("halo_glow", 180, 20, 12), *LIGHT), z=252))
    # Recessed glowing halo backplate
    parts.append(s3d.at(s3d.material(s3d.box("halo_backlight", 160, 12, 180), *LIGHT), y=64, z=60))
    # Magnum bottle seated on the stand step
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bottle_body", 96, 180), *BOTTLE), z=40))
        parts.append(s3d.at(s3d.material(s3d.cone("bottle_shoulder", 96, 48, d2=36), *BOTTLE), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bottle_neck", 36, 64), *BOTTLE), z=268))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bottle_cap", 42, 28), *CAP), z=332))
    return s3d.assembly("fx_vip_bottle_glorifier", *parts)
