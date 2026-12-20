"""Festive firework display rack with chakra ground spinners and anar fountains."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
RED = ("painted_metal", "#D42626")
BLUE = ("painted_metal", "#2658C4")
GREEN = ("painted_metal", "#26A848")
GOLD = ("painted_metal", "#E8B828")
CERAMIC = ("ceramic", "#C45432")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Stepped pine vendor tray (560 x 340 x 48 at z=0)
    tray_base = s3d.at(s3d.material(s3d.box("tray_base", 560, 340, 24), *PINE), z=0)
    tray_rim_l = s3d.at(s3d.material(s3d.box("tray_rim_l", 24, 340, 24), *PINE), x=-268, z=24)
    tray_rim_r = s3d.at(s3d.material(s3d.box("tray_rim_r", 24, 340, 24), *PINE), x=268, z=24)
    tray_rim_f = s3d.at(s3d.material(s3d.box("tray_rim_f", 512, 24, 24), *PINE), y=-158, z=24)
    tray_rim_b = s3d.at(s3d.material(s3d.box("tray_rim_b", 512, 24, 24), *PINE), y=158, z=24)
    parts.extend([tray_base, tray_rim_l, tray_rim_r, tray_rim_f, tray_rim_b])

    # 3 colorful coiled paper chakra wheels on brass stands
    with s3d.facets(8):
        for idx, (cx, mat) in enumerate(((-170, RED), (0, BLUE), (170, GREEN))):
            stand = s3d.at(s3d.material(s3d.cylinder(f"chakra_stand_{idx}", 36, 120), *BRASS), x=cx, y=40, z=24)
            wheel = s3d.at(s3d.material(s3d.cylinder(f"chakra_wheel_{idx}", 140, 16), *mat), x=cx, y=40, z=144)
            parts.extend([stand, wheel])

        # 2 conical anar fountains in terracotta pots
        for idx, cx in enumerate((-120, 120)):
            pot = s3d.at(s3d.material(s3d.cone(f"anar_pot_{idx}", 110, 140, d2=70), *CERAMIC), x=cx, y=-80, z=24)
            cone = s3d.at(s3d.material(s3d.cone(f"anar_cone_{idx}", 70, 180, d2=16), *GOLD), x=cx, y=-80, z=164)
            parts.extend([pot, cone])

    return s3d.assembly("wf_diwali_chakra_spinner_rack", *parts)
