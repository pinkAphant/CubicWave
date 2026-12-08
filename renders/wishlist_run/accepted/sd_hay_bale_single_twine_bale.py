"""Rectangular bound hay bale with two recessed sisal twine bands."""
import sand3d as s3d

STRAW = ("pine", "#CFA64E")
TWINE = ("fabric", "#B89248")


def build():
    parts = []
    core = s3d.chamfer(s3d.material(s3d.box("straw_bale_core", 920, 460, 380), *STRAW), 24)
    parts.append(core)
    for x in (-230, 230):
        parts.append(s3d.at(s3d.material(s3d.box(f"twine_band_{x}", 18, 460, 380), *TWINE), x=x, z=0))
    return s3d.assembly("sd_hay_bale_single_twine_bale", *parts)
