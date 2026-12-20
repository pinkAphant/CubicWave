"""sd_yard_inflatable_purple_dragon_rooftop — 1350x1200x1850 mm inflatable Halloween dragon.

Plump fabric (#6B2E9E) dragon body on a 1200x1200x120 base, outstretched dark bat
wings, painted_metal (#FF8E24) belly plates, glowing (#72FF4E) nostrils.
"""
import sand3d as s3d

FABRIC = ("fabric", "#6B2E9E")
WING = ("fabric", "#22252B")
PLATE = ("painted_metal", "#FF8E24")
GLOW = ("light", "#72FF4E")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "body",
    "mass_kg": {"body": 18.0},
    "root_extras": {"propRole": "yard_inflatable", "socketType": "floor", "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.box("base", 1200, 1200, 120), *FABRIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("body", 760), *FABRIC), z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("head", 420), *FABRIC), y=-320, z=740))
        parts.append(s3d.at(s3d.material(s3d.sphere("snout", 240), *FABRIC), y=-520, z=800))
        parts.append(s3d.at(s3d.material(s3d.sphere("nostril_l", 60), *GLOW), x=-60, y=-620, z=880))
        parts.append(s3d.at(s3d.material(s3d.sphere("nostril_r", 60), *GLOW), x=60, y=-620, z=880))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_l", 90, 220, d2=20), *WING), x=-110, y=-260, z=1060, rx=-15))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_r", 90, 220, d2=20), *WING), x=110, y=-260, z=1060, rx=-15))
        parts.append(s3d.at(s3d.material(s3d.cone("tail", 300, 560, d2=40), *FABRIC), y=340, z=300, rx=75))
        parts.append(s3d.at(s3d.material(s3d.box("wing_l", 420, 40, 520), *WING), x=-555, z=520, ry=12))
        parts.append(s3d.at(s3d.material(s3d.box("wing_r", 420, 40, 520), *WING), x=555, z=520, ry=-12))
        parts.append(s3d.at(s3d.material(s3d.box("belly_plate_1", 300, 60, 120), *PLATE), y=-360, z=300))
        parts.append(s3d.at(s3d.material(s3d.box("belly_plate_2", 260, 60, 120), *PLATE), y=-360, z=460))
        parts.append(s3d.at(s3d.material(s3d.box("belly_plate_3", 220, 60, 120), *PLATE), y=-360, z=620))
    return s3d.assembly("sd_yard_inflatable_purple_dragon_rooftop", *parts)
