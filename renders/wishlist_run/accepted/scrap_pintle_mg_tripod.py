"""scrap_pintle_mg_tripod — 980x1280x1180 mm sandbagged tripod pintle-mount scrap machine-gun nest.

Heavy M2-style `steel` (#383c42) tripod with T&E screw, rectangular receiver with
perforated barrel jacket, side `painted_metal` (#4c583e) ammo can, and spade grips.
"""
import sand3d as s3d

STEEL = ("steel", "#383C42")
DARK = ("steel", "#4A4E54")
OLIVE = ("painted_metal", "#4C583E")
BRASS = ("brass", "#C9963B")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 42.0},
    "root_extras": {"propRole": "scrap_mg_tripod", "socketType": "power_socket", "contactDots": []},
}


def build():
    parts = []
    # heavy M2-style tripod: three splayed legs + hub
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((0, -430), (-380, 300), (380, 300))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_leg_%d" % i, 44, 900), *STEEL),
                                x=lx, y=ly, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_foot_%d" % i, 90, 20), *DARK),
                                x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_hub", 120, 120), *STEEL), z=820))
        # pintle post + T&E screw
        parts.append(s3d.at(s3d.material(s3d.cylinder("pintle_post", 70, 160), *DARK), z=940))
        parts.append(s3d.at(s3d.material(s3d.cylinder("te_screw", 30, 220), *BRASS), x=0, y=120, z=900, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("te_handle", 24, 120), *BRASS), x=-60, y=330, z=900, ry=90))

    # rectangular receiver + perforated barrel jacket + barrel
    parts.append(s3d.at(s3d.material(s3d.box("body", 150, 560, 170), *DARK), z=1010))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.tube("barrel_jacket", 96, 60, 520), *STEEL), y=-280, z=1095, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel", 40, 620), *DARK), y=-260, z=1095, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("muzzle_brake", 60, 90), *BRASS), y=-880, z=1095, rx=90))
    # side ammo can
    parts.append(s3d.at(s3d.material(s3d.box("ammo_can", 120, 260, 160), *OLIVE), x=135, y=60, z=1010))
    # spade grips
    for sx in (-90, 90):
        parts.append(s3d.at(s3d.material(s3d.box("spade_grip_%d" % sx, 30, 60, 120), *DARK), x=sx, y=300, z=1000))
    return s3d.assembly("scrap_pintle_mg_tripod", *parts)
