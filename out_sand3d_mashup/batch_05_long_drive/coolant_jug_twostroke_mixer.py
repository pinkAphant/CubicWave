"""Trabant/moped 2-stroke oil mixing bottle with graduated side dosing chamber (155x90x260 mm)."""
import sand3d as s3d

TRANSLUCENT = ("plastic", "#D4D8CC")
CAP_RED = ("plastic", "#C42E28")
OIL_TINT = ("plastic", "#4E7854")


def build():
    parts = []
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("main_tank", 105, 88, 195), *TRANSLUCENT), 10), x=-22, z=0))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("dose_tube", 42, 54, 150), *OIL_TINT), 6), x=52, z=65))
    parts.append(s3d.at(s3d.material(s3d.box("feed_bridge", 48, 30, 24), *TRANSLUCENT), x=32, z=24))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_neck", 32, 32), *TRANSLUCENT), x=-22, z=192))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_cap", 38, 22), *CAP_RED), x=-22, z=222))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dose_neck", 26, 26), *TRANSLUCENT), x=52, z=212))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dose_cap", 32, 22), *CAP_RED), x=52, z=236))
    asm = s3d.assembly("coolant_jug_twostroke_mixer", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
