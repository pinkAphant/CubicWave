"""Paladin Winged Greathelm 360x310x420 mm seated at z=0: gleaming chrome knight helm flanked by twin sculpted brass angel wings and visor cross."""
import sand3d as s3d

CHROME = ("chrome", "#DCE4EC")
BRASS = ("brass", "#E2B44C")
STEEL = ("steel", "#343A42")


def build():
    parts = []
    with s3d.facets(10):
        # Collar ring seated at z=0
        collar = s3d.at(s3d.material(s3d.cylinder("collar_ring", 220, 24), *CHROME), z=0)
        # Main helm dome + visor band
        dome = s3d.at(s3d.material(s3d.sphere("helm_dome", 220), *CHROME), z=120)
        visor_band = s3d.at(s3d.material(s3d.cylinder("visor_band", 228, 48), *STEEL), z=170)
        parts.extend([collar, dome, visor_band])

        # Visor cross
        cross_v = s3d.at(s3d.material(s3d.box("visor_cross_v", 24, 24, 150), *BRASS), y=-112, z=110)
        cross_h = s3d.at(s3d.material(s3d.box("visor_cross_h", 150, 24, 24), *BRASS), y=-112, z=180)
        parts.extend([cross_v, cross_h])

        # Twin sculpted brass angel wings
        for side, sx in [("l", -1), ("r", 1)]:
            wing_base = s3d.at(s3d.material(s3d.box(f"wing_base_{side}", 44, 32, 180), *BRASS), x=sx * 135, z=140)
            wing_mid = s3d.at(s3d.material(s3d.box(f"wing_mid_{side}", 60, 24, 140), *BRASS), x=sx * 165, z=200, ry=sx * 18)
            wing_tip = s3d.at(s3d.material(s3d.wedge(f"wing_tip_{side}", 40, 20, 80), *BRASS), x=sx * 185, z=320, ry=sx * 28)
            parts.extend([wing_base, wing_mid, wing_tip])

    return s3d.assembly("rpg_helm_paladin_winged", *parts)
