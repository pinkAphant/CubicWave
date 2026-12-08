"""Pair of red leather boxing gloves mounted upright on a twin-post drying stand."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
STEEL = ("steel", "#23262C")
LEATHER = ("leather", "#C92424")
WHITE = ("fabric", "#F2F2EE")


def build():
    parts = []
    # Twin-post drying stand seated at z=0
    base = s3d.at(s3d.material(s3d.box("stand_base", 320, 210, 24), *WALNUT), z=0)
    parts.append(base)

    with s3d.facets(8):
        for side, px in [("left", -110), ("right", 110)]:
            post = s3d.at(s3d.material(s3d.cylinder(f"stand_post_{side}", 24, 236), *STEEL), x=px, z=24)
            parts.append(post)

        # Plump leather boxing gloves with white cuffs
        for side, px in [("left", -110), ("right", 110)]:
            cuff = s3d.at(s3d.material(s3d.cylinder(f"glove_cuff_{side}", 96, 48), *WHITE), x=px, z=120)
            fist = s3d.at(s3d.material(s3d.sphere(f"glove_fist_{side}", 140), *LEATHER), x=px, z=120)
            thumb = s3d.at(s3d.material(s3d.sphere(f"glove_thumb_{side}", 56), *LEATHER), x=px + (56 if side == "left" else -56), z=150)
            parts.extend([cuff, fist, thumb])

    return s3d.assembly("hobby_boxing_gloves_rack_pair", *parts)
