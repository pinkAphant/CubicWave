"""Archmage Robe Valet Stand 640x520x1720 mm seated at z=0: turned walnut coat stand draped in velvet gold-trimmed robes with side hook holding a wizard hat."""
import sand3d as s3d

WALNUT = ("walnut", "#543622")
VELVET = ("velvet", "#283878")
GOLD = ("brass", "#D8A84E")

WIDTH = 640
DEPTH = 520
HEIGHT = 1720


def build():
    parts = []
    with s3d.facets(10):
        # Turned walnut coat stand base + post + finial
        parts.append(s3d.material(s3d.cone("stand_base", 420, 60, d2=240), *WALNUT))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_post", 64, 1560), *WALNUT), z=60))
        parts.append(s3d.at(s3d.material(s3d.sphere("post_finial", 100), *WALNUT), z=1620))

        # Draped velvet robe skirt + bodice + collar
        parts.append(s3d.at(s3d.material(s3d.cone("robe_skirt", 440, 1120, d2=260), *VELVET), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("robe_bodice", 280, 340), *VELVET), z=1120))
        parts.append(s3d.at(s3d.material(s3d.cone("robe_collar", 220, 120, d2=120), *GOLD), z=1440))

        # Side hook arm + hanging wizard hat
        parts.append(s3d.at(s3d.material(s3d.box("hat_hook_arm", 220, 36, 36), *WALNUT), x=140, z=1520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_brim", 260, 24), *VELVET), x=220, z=1240))
        parts.append(s3d.at(s3d.material(s3d.cone("hat_cone", 180, 320, d2=20), *VELVET), x=220, z=1260))
        parts.append(s3d.at(s3d.material(s3d.box("hat_gold_band", 190, 190, 24), *GOLD), x=220, z=1300))

    return s3d.assembly("armor_stand_wizard_robe", *parts)
