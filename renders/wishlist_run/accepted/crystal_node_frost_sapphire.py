"""Frost Sapphire Crystal Node 780x740x1240 mm seated at z=0: snow mound, deep blue sapphire blades, frost aura."""
import sand3d as s3d

SNOW = ("snow", "#e6f2fa")
SAPPHIRE = ("glass", "#2878e8")
FROST = ("light", "#88d8ff")


def build():
    with s3d.facets(6):
        mound = s3d.at(s3d.material(s3d.cone("snow_mound", 780, 220, d2=420), *SNOW), z=0)
        blade_main = s3d.at(s3d.material(s3d.cone("sapphire_main_blade", 260, 1020, d2=0), *SAPPHIRE), z=220)
        blade_l = s3d.at(s3d.material(s3d.cone("sapphire_blade_l", 200, 720, d2=0), *SAPPHIRE), x=-220, y=40, z=120, ry=18)
        blade_r = s3d.at(s3d.material(s3d.cone("sapphire_blade_r", 200, 760, d2=0), *SAPPHIRE), x=220, y=-40, z=120, ry=-18)
        blade_b = s3d.at(s3d.material(s3d.cone("sapphire_blade_b", 180, 640, d2=0), *SAPPHIRE), y=200, z=120, rx=-16)
        blade_f = s3d.at(s3d.material(s3d.cone("sapphire_blade_f", 180, 600, d2=0), *SAPPHIRE), y=-200, z=120, rx=16)
        aura = s3d.at(s3d.material(s3d.cone("frost_aura", 340, 320, d2=0), *FROST), z=220)
    return s3d.assembly("crystal_node_frost_sapphire", mound, blade_main, blade_l, blade_r, blade_b, blade_f, aura)
