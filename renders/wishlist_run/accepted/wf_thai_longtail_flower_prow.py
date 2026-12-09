"""Ceremonial Thai longtail boat-prow sculpture draped in marigold garlands."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
PINK = ("fabric", "#E0287A")
GOLD = ("fabric", "#F5C518")


def build():
    parts = []
    # Swept upturned oak bow seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("prow_base", 220, 180, 420), *OAK), x=-420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("prow_sweep", 220, 160, 420), *OAK), x=-220, z=220, ry=-22))
    parts.append(s3d.at(s3d.material(s3d.box("prow_crest", 260, 120, 240), *OAK), x=20, z=520, ry=-38))
    parts.append(s3d.at(s3d.material(s3d.box("prow_tip", 160, 90, 180), *OAK), x=220, z=680, ry=-48))
    # Draped marigold and pink fabric garlands
    parts.append(s3d.at(s3d.material(s3d.box("garland_pink", 680, 190, 48), *PINK), x=-120, z=260, ry=-22))
    parts.append(s3d.at(s3d.material(s3d.box("garland_gold", 420, 170, 48), *GOLD), x=80, z=540, ry=-38))
    return s3d.assembly("wf_thai_longtail_flower_prow", *parts)
