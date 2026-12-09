"""Wooden tabletop embroidery hoop clamp stand with circular hoop and linen."""
import sand3d as s3d

OAK = ("oak", "#B58352")
BIRCH = ("birch", "#D9BA8C")
FABRIC = ("fabric", "#F6F2E8")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Oak base seated at z=0
    base = s3d.chamfer(s3d.box("oak_base", 260, 160, 24), 4)
    parts.append(s3d.at(s3d.material(base, *OAK), z=0))

    # Vertical oak post + articulated arm gripping circular hoop
    with s3d.facets(8):
        post = s3d.at(s3d.material(s3d.cylinder("oak_post", 28, 240), *OAK), x=-96, z=24)
        arm = s3d.at(s3d.material(s3d.cylinder("oak_arm", 22, 110), *OAK), x=-96, z=264, ry=90)
        parts.extend([post, arm])

        # Circular birch embroidery hoop (outer dia 220, inner dia 196, thickness 16)
        hoop_outer = s3d.cylinder("birch_hoop_outer", 220, 16)
        hoop_cut = s3d.at(s3d.cylinder("birch_hoop_cut", 196, 24), z=-4)
        hoop = s3d.cut(hoop_outer, hoop_cut)
        parts.append(s3d.at(s3d.material(hoop, *BIRCH), x=20, z=120, rx=90))

        # Stretched linen fabric disc inside hoop
        linen = s3d.cylinder("linen_fabric", 198, 10)
        parts.append(s3d.at(s3d.material(linen, *FABRIC), x=20, z=120, rx=90))

    return s3d.assembly("hobby_embroidery_hoop_stand", *parts)
