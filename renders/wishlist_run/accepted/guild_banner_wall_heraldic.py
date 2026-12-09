"""Wall Heraldic Shield & Cross-Swords 680x160x920 mm seated at z=0: walnut plaque, crossed steel greatswords, painted_metal crest shield."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
STEEL = ("steel", "#9AA4AE")
BLUE = ("painted_metal", "#224488")
GOLD = ("brass", "#D8A84E")


def build():
    parts = []
    plaque = s3d.at(s3d.material(s3d.box("walnut_plaque", 680, 36, 920), *WALNUT), y=62, z=0)
    parts.append(plaque)
    # crossed greatsword blades rising behind the shield
    for i, sx in enumerate((-1, 1)):
        blade = s3d.at(s3d.material(s3d.box(f"crossed_blade_{i}", 44, 14, 620), *STEEL),
                       x=sx * 150, y=30, z=260, ry=sx * 24)
        parts.append(blade)
        guard = s3d.at(s3d.material(s3d.box(f"crossed_guard_{i}", 150, 20, 26), *GOLD),
                       x=sx * 230, y=30, z=250, ry=sx * 24)
        parts.append(guard)
    # heraldic shield: faceted octagon disc with a cross emblem
    shield = s3d.at(s3d.material(s3d.cylinder("crest_shield", 420, 40), *BLUE),
                    y=24, z=430, rx=90)
    parts.append(shield)
    cross_v = s3d.at(s3d.material(s3d.box("shield_cross_v", 60, 16, 300), *GOLD), y=-12, z=280)
    cross_h = s3d.at(s3d.material(s3d.box("shield_cross_h", 300, 16, 60), *GOLD), y=-12, z=400)
    parts += [cross_v, cross_h]
    return s3d.assembly("guild_banner_wall_heraldic", *parts)
