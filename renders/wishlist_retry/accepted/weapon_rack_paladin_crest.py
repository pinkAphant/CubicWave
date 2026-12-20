"""weapon_rack_paladin_crest — 760x520x1840 mm Paladin crest armor pedestal.

White marble pedestal bearing a chrome breastplate with brass shoulder wings
and a faceted warhammer, crowned by a brass halo ring.
"""
import sand3d as s3d

MARBLE = ("marble", "#e4e0d6")
CHROME = ("chrome", "#dce4ec")
BRASS = ("brass", "#e2b44c")
STEEL = ("steel", "#3a3f45")


def build():
    parts = []
    # marble pedestal: base slab, tapered column, cap slab
    parts.append(s3d.material(s3d.box("pedestal_base", 760, 520, 120), *MARBLE))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_column", 420, 300, 900), *MARBLE), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_cap", 560, 380, 90), *MARBLE), z=1020))

    # chrome breastplate torso on the cap
    parts.append(s3d.at(s3d.material(s3d.box("breastplate", 420, 220, 420), *CHROME), z=1110))
    parts.append(s3d.at(s3d.material(s3d.wedge("breastplate_chamfer", 420, 220, 120), *CHROME), z=1530))
    # brass shoulder wings
    parts.append(s3d.at(s3d.material(s3d.box("shoulder_wing_-1", 160, 200, 40), *BRASS), x=-270, z=1480, ry=20))
    parts.append(s3d.at(s3d.material(s3d.box("shoulder_wing_1", 160, 200, 40), *BRASS), x=270, z=1480, ry=-20))
    # halo ring above the breastplate
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.torus("halo_ring", 260, 26), *BRASS), z=1700, rx=90))

    # warhammer planted beside the torso, head resting on the cap
    parts.append(s3d.at(s3d.material(s3d.cylinder("hammer_handle", 44, 700), *STEEL), x=300, y=60, z=1110))
    parts.append(s3d.at(s3d.material(s3d.box("hammer_head", 220, 110, 130), *CHROME), x=300, y=60, z=1710))
    return s3d.assembly("weapon_rack_paladin_crest", *parts)
