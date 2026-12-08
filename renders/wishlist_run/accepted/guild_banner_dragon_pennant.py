"""Dragon-Crested Tall Pennant 640x440x2420 mm seated at z=0.

Steel tripod stand with dragon-head finial flying a long tapered crimson pennant.
"""
import sand3d as s3d

STEEL = ("steel", "#343840")
CRIMSON = ("fabric", "#B82424")
GOLD = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        # tripod stand seated at z=0
        for i, (lx, ly) in enumerate(((-220, -160), (220, -160), (0, 220))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stand_leg_{i}", 40, 1200), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_pole", 56, 2200), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("dragon_head_finial", 120), *GOLD), z=2300))
        # long tapered crimson pennant
        parts.append(s3d.at(s3d.material(s3d.wedge("pennant", 420, 24, 1100), *CRIMSON), x=210, z=1100))
    return s3d.assembly("guild_banner_dragon_pennant", *parts)
