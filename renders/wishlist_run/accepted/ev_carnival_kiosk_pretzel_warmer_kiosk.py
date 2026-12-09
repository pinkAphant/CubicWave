"""Stylized low-poly carnival pretzel warmer kiosk with glass showcase and rotating tree."""
import sand3d as s3d

RED = ("painted_metal", "#B82820")
GLASS = ("glass", "#9EC4D8")
STEEL = ("steel", "#C4CCCD")
MUSTARD = ("painted_metal", "#E0B028")
CHROME = ("chrome", "#D0D6DC")
LIGHT = ("light", "#FFE28A")


def build():
    parts = []
    # 4-sided painted_metal cabinet base (1400 x 950 x 920)
    parts.append(s3d.at(s3d.material(s3d.box("kiosk_cabinet_base", 1400, 950, 920), *RED), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("kiosk_counter_top", 1440, 990, 40), *CHROME), z=920))

    # 4-sided glass heated showcase (z=960..1460)
    parts.append(s3d.at(s3d.material(s3d.box("showcase_glass_front", 1320, 20, 500), *GLASS), y=-420, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("showcase_glass_back", 1320, 20, 500), *GLASS), y=420, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("showcase_glass_left", 20, 840, 500), *GLASS), x=-660, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("showcase_glass_right", 20, 840, 500), *GLASS), x=660, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("showcase_top_frame", 1360, 880, 40), *CHROME), z=1460))

    # Rotating steel pretzel tree + mustard pumps on counter
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pretzel_tree_rod", 36, 320), *STEEL), x=-380, y=120, z=960))
        parts.append(s3d.at(s3d.material(s3d.sphere("pretzel_tree_top", 140), *STEEL), x=-380, y=120, z=1260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mustard_pump_1", 64, 220), *MUSTARD), x=280, y=120, z=960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mustard_pump_2", 64, 220), *MUSTARD), x=420, y=120, z=960))

    # Overhead canopy roof (z=1460..1620) + glowing signboard (z=1620..2250)
    parts.append(s3d.at(s3d.material(s3d.box("kiosk_canopy_roof", 1440, 990, 160), *RED), z=1460))
    parts.append(s3d.at(s3d.material(s3d.box("kiosk_signboard", 1240, 120, 630), *RED), y=280, z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("kiosk_sign_glow", 1120, 20, 480), *LIGHT), y=214, z=1690))

    return s3d.assembly("ev_carnival_kiosk_pretzel_warmer_kiosk", *parts)
