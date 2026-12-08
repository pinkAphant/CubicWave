"""compact_powder_puff — 76x76x20 mm round pressed-powder compact in rose-gold copper.

Hinged shell (s3d.joint('powder_compact_hinge', ...)) with inner powder pan and fabric puff.
Seated flush at z=0.
"""
import sand3d as s3d

COPPER = ("copper", "#D99A88")
POWDER = ("fabric", "#F5ECEE")
PINK = ("fabric", "#E8B4B8")


def build():
    with s3d.facets(24):
        base = s3d.at(s3d.material(s3d.cylinder("compact_base", 76, 10), *COPPER), z=0)
        pan = s3d.at(s3d.material(s3d.cylinder("powder_pan", 60, 4), *POWDER), z=10)
        lid = s3d.at(s3d.material(s3d.cylinder("compact_lid", 76, 10), *COPPER), z=10)
        puff = s3d.at(s3d.material(s3d.box("fabric_puff", 40, 40, 4), *PINK), z=16)
    lid_group = s3d.group("compact_lid_group", lid, puff)
    s3d.joint("powder_compact_hinge", lid_group, on=s3d.bbox(base, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 100))
    return s3d.assembly("compact_powder_puff", base, pan, lid_group)
