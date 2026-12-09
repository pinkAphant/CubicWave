"""Mithril Armor Display Stand 640x500x1740 mm seated at z=0: walnut octagonal plinth supporting gleaming blue-tinted painted_metal chest armor, gauntlets, and kite shield."""
import sand3d as s3d

WALNUT = ("walnut", "#523420")
MITHRIL = ("painted_metal", "#4672B8")
STEEL = ("brushed_steel", "#B8C4D4")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("plinth_base", 520, 120), *WALNUT))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_column", 220, 1080), *WALNUT), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_cap", 340, 60), *WALNUT), z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("armor_torso", 420, 240, 480), *MITHRIL), z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("armor_pauldron_l", 140, 260, 120), *MITHRIL), x=-270, z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("armor_pauldron_r", 140, 260, 120), *MITHRIL), x=270, z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("armor_helm", 220, 220, 240), *MITHRIL), z=1500))
    parts.append(s3d.at(s3d.material(s3d.box("armor_gauntlet_l", 110, 110, 160), *STEEL), x=-270, z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("armor_gauntlet_r", 110, 110, 160), *STEEL), x=270, z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("kite_shield", 340, 40, 620), *MITHRIL), x=340, y=-60, z=1120))
    return s3d.assembly("armor_stand_mithril_dummy", *parts)
