"""Miniature vampire bat casket with hinged lid and sleeping bat."""
import sand3d as s3d

WALNUT = ("walnut", "#3A221A")
VELVET = ("velvet", "#6E1826")
BRASS = ("brass", "#D4A23E")
BAT = ("plastic", "#202226")

WIDTH = 420
DEPTH = 760
HEIGHT = 320


def build():
    parts = []
    with s3d.facets(6):
        base = s3d.at(s3d.material(s3d.cylinder("hexagonal_coffin_base", 420, 220), *WALNUT), z=0)
        parts.append(base)
        cushion = s3d.at(s3d.material(s3d.cylinder("velvet_cushion", 380, 30), *VELVET), z=220)
        parts.append(cushion)
        lid = s3d.at(s3d.material(s3d.cylinder("hexagonal_coffin_lid", 420, 70), *WALNUT), z=250)
        parts.append(s3d.joint("mini_lid_hinge", lid, on=s3d.bbox(base, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))
    for i, x in enumerate((-145, 145)):
        parts.append(s3d.at(s3d.material(s3d.box(f"brass_hinge_{i}", 40, 24, 60), *BRASS), x=x, y=368, z=220))
    with s3d.facets(4):
        bat_body = s3d.at(s3d.material(s3d.sphere("sleeping_bat_body", 100), *BAT), y=-20, z=250)
        parts.append(bat_body)
        for i, x in enumerate((-75, 75)):
            parts.append(s3d.at(s3d.material(s3d.wedge(f"folded_bat_wing_{i}", 100, 180, 20), *BAT), x=x, y=-20, z=250))
        for i, x in enumerate((-25, 25)):
            parts.append(s3d.at(s3d.material(s3d.cone(f"bat_ear_{i}", 30, 40, d2=10), *BAT), x=x, y=20, z=320))
    return s3d.assembly("sd_vampire_coffin_pet_bat_mini_casket", *parts)
