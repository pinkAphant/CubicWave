"""Stylized low-poly championship chalice trophy statuette (340x340x620mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
CHROME = ("chrome", "#DCE2EA")
GOLD = ("brass", "#E0B43E")


def build():
    parts = []
    with s3d.facets(8):
        # Stepped octagonal walnut plinth
        plinth_1 = s3d.at(s3d.material(s3d.cylinder("plinth_base", 340, 48), *WALNUT), z=0)
        plinth_2 = s3d.at(s3d.material(s3d.cylinder("plinth_step", 240, 44), *WALNUT), z=48)
        stem = s3d.at(s3d.material(s3d.cylinder("chalice_stem", 48, 160), *CHROME), z=92)
        parts.extend([plinth_1, plinth_2, stem])

        # Flared twin-handled chalice cup
        cup_base = s3d.at(s3d.material(s3d.cone("chalice_foot", 110, 36, d2=160), *CHROME), z=252)
        cup_bowl = s3d.at(s3d.material(s3d.cone("chalice_bowl", 160, 180, d2=340), *CHROME), z=288)
        cup_rim = s3d.at(s3d.material(s3d.torus("chalice_rim", 320, 20), *GOLD), z=468)
        parts.extend([cup_base, cup_bowl, cup_rim])

        # Twin side handles
        for side, sx in [("left", -1), ("right", 1)]:
            h_arm = s3d.at(s3d.material(s3d.box(f"handle_arm_{side}", 24, 24, 110), *CHROME), x=sx * 160, z=340)
            h_top = s3d.at(s3d.material(s3d.box(f"handle_top_{side}", 60, 24, 24), *CHROME), x=sx * 135, z=430)
            parts.extend([h_arm, h_top])

    return s3d.assembly("ev_award_statuette_chalice_champ_cup", *parts)
