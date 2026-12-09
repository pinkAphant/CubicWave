"""Tribal Chieftain Spear Totem 740x480x2340 mm seated at z=0: oak pole, twin steel spears, tattered hide banner, feather crown."""
import sand3d as s3d

OAK = ("oak", "#644026")
STEEL = ("steel", "#8C96A0")
BANNER = ("fabric", "#B82828")
FEATHER = ("fabric", "#E8E2D0")
GEM = ("light", "#FFAA2B")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth", 480, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_pole", 110, 2040), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("spear_tip_l", 90), *STEEL), x=-325, z=2250))
        parts.append(s3d.at(s3d.material(s3d.sphere("spear_tip_r", 90), *STEEL), x=325, z=2250))
        parts.append(s3d.at(s3d.material(s3d.sphere("crown_orb", 140), *GEM), z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("spear_l", 36, 36, 1180), *STEEL), x=-325, z=1160))
    parts.append(s3d.at(s3d.material(s3d.box("spear_r", 36, 36, 1180), *STEEL), x=325, z=1160))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar", 740, 40, 40), *OAK), z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("banner_top", 420, 24, 340), *BANNER), y=-66, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("banner_tail_l", 120, 24, 260), *BANNER), x=-150, y=-66, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("banner_tail_r", 120, 24, 260), *BANNER), x=150, y=-66, z=960))
    return s3d.assembly("totem_chief_war_banner", *parts)
