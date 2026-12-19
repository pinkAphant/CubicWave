"""Traditional pinched terracotta clay diya lamp with ghee and glowing flame."""
import sand3d as s3d

CLAY = ("ceramic", "#B85A32")
GHEE = ("ceramic", "#F4E3B5")
FLAME = ("light", "#FFAA2B")


def build():
    parts = []
    with s3d.facets(10):
        # Teardrop-pinched terracotta clay bowl (120 x 140 x 36)
        bowl_outer = s3d.at(
            s3d.material(s3d.loft("diya_clay_bowl", s3d.at(s3d.ellipse(68, 68), z=0), s3d.at(s3d.ellipse(120, 140), z=36)), *CLAY),
            z=0,
        )
        bowl_cav = s3d.at(
            s3d.loft("diya_bowl_cav", s3d.at(s3d.ellipse(48, 48), z=10), s3d.at(s3d.ellipse(104, 124), z=40), s3d.at(s3d.ellipse(104, 124), z=56)),
            z=0,
        )
        bowl = s3d.cut(bowl_outer, bowl_cav)
        parts.append(bowl)

        # Ghee pool inside bowl
        ghee_pool = s3d.at(s3d.material(s3d.cylinder("diya_ghee_pool", 96, 10), *GHEE), z=10)
        parts.append(ghee_pool)

        # Glowing cotton-wick flame (reaches z=55)
        flame = s3d.at(s3d.material(s3d.cone("diya_flame", 18, 36, d2=2), *FLAME), z=20)
        parts.append(flame)

    return s3d.assembly("wf_diwali_diya_clay_pinched", *parts)
