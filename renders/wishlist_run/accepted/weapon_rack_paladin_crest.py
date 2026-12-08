"""weapon_rack_paladin_crest — 760x520x1840 mm Paladin crest armor pedestal.

White marble pedestal bearing a gleaming chrome breastplate, brass shoulder
wings, and a warhammer on a stand.
"""
import sand3d as s3d

MARBLE = ("marble", "#e4e0d6")
CHROME = ("chrome", "#dce4ec")
BRASS = ("brass", "#e2b44c")
STEEL = ("steel", "#3a3f45")
OAK = ("oak", "#7a5230")


def build():
    parts = []
    # marble pedestal: plinth, shaft, cap
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("pedestal_plinth", 560, 120), *MARBLE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_shaft", 380, 900), *MARBLE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_cap", 520, 80), *MARBLE), z=1020))

    # chrome breastplate torso on the cap
    parts.append(s3d.at(s3d.material(s3d.box("breastplate_torso", 420, 240, 480), *CHROME), z=1100))
    parts.append(s3d.at(s3d.material(s3d.wedge("breastplate_crown", 420, 240, 120), *CHROME), z=1580))

    # brass shoulder wings
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"shoulder_wing_{sx}", 160, 60, 260), *BRASS),
                            x=sx * 290, z=1380, ry=sx * 20))

    # warhammer on a stand beside the pedestal
    parts.append(s3d.at(s3d.material(s3d.box("hammer_stand", 200, 200, 60), *MARBLE), x=280, z=0))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hammer_handle", 40, 1100), *OAK), x=280, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("hammer_head", 260, 120, 140), *STEEL), x=280, z=1160))
    parts.append(s3d.at(s3d.material(s3d.box("hammer_crest", 80, 140, 180), *BRASS), x=280, z=1140))

    return s3d.assembly("weapon_rack_paladin_crest", *parts)
