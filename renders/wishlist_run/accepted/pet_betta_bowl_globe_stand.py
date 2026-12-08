"""Suspended glass betta fish bowl hanging from a curved wrought-iron C-stand."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
GLASS = ("glass", "#D8F2FA")
SAND = ("sand", "#D9C4A0")
LEAF = ("leaf", "#2A8A3E")
BETTA = ("glossy_plastic", "#D42626")


def build():
    parts = []
    with s3d.facets(8):
        # Wrought-iron C-stand base and curved hook arm (240 x 240 x 280)
        base = s3d.at(s3d.material(s3d.cylinder("c_stand_base", 160, 16), *STEEL), x=40, z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("c_stand_stem", 18, 264), *STEEL), x=111, z=16)
        hook = s3d.at(s3d.material(s3d.cylinder("c_stand_hook", 14, 110), *STEEL), x=111, z=273, ry=90)
        parts.extend([base, stem, hook])

        # Suspended glass sphere bowl
        bowl_outer = s3d.at(s3d.material(s3d.sphere("glass_bowl", 150), *GLASS), x=-25, z=60)
        bowl_cut = s3d.at(s3d.cylinder("bowl_cut", 110, 60), x=-25, z=155)
        bowl = s3d.cut(bowl_outer, bowl_cut)
        parts.append(bowl)

        # Sand gravel bed, fern plant, and tiny red betta fish
        gravel = s3d.at(s3d.material(s3d.cylinder("gravel_bed", 116, 24), *SAND), x=-25, z=62)
        fern = s3d.at(s3d.material(s3d.cone("fern_plant", 48, 68), *LEAF), x=-25, z=86)
        betta = s3d.at(s3d.material(s3d.sphere("betta_fish", 22), *BETTA), x=-25, y=-18, z=135)
        parts.extend([gravel, fern, betta])

    return s3d.assembly("pet_betta_bowl_globe_stand", *parts)
