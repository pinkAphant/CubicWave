"""Charcoal yakisugi machiya sliding entry door with noren awning."""
import sand3d as s3d

YAKISUGI = ("walnut", "#262528")
SHOJI = ("light", "#f2ead8")
NOREN = ("fabric", "#24385C")
STONE = ("concrete", "#7A7B78")


def build():
    parts = []
    # Stone threshold step at z=0..60
    parts.append(s3d.at(s3d.material(s3d.box("threshold_step", 450, 1600, 60), *STONE), z=0))

    # Left & right door jambs (z=60..2080)
    parts.append(s3d.at(s3d.material(s3d.box("jamb_left", 120, 120, 2020), *YAKISUGI), x=0, y=-740, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_right", 120, 120, 2020), *YAKISUGI), x=0, y=740, z=60))
    # Top lintel beam (z=2080..2150)
    parts.append(s3d.at(s3d.material(s3d.box("top_lintel", 140, 1600, 70), *YAKISUGI), x=0, y=0, z=2080))

    # Sliding shoji door panel seated on threshold (z=60..2080)
    parts.append(s3d.at(s3d.material(s3d.box("shoji_panel", 44, 1340, 2020), *SHOJI), x=20, y=0, z=60))
    # Wooden lattice muntins on sliding door
    for mz in (420, 840, 1260, 1680):
        parts.append(s3d.at(s3d.material(s3d.box(f"muntin_h_{mz}", 56, 1340, 36), *YAKISUGI), x=20, y=0, z=mz))
    for my in (-440, -220, 0, 220, 440):
        parts.append(s3d.at(s3d.material(s3d.box(f"muntin_v_{my}", 56, 36, 2020), *YAKISUGI), x=20, y=my, z=60))

    # Hanging noren awning curtain under lintel
    parts.append(s3d.at(s3d.material(s3d.box("noren_curtain", 24, 1360, 420), *NOREN), x=-40, y=0, z=1620))

    return s3d.assembly("shenmue_machiya_sliding_door_entry", *parts)
