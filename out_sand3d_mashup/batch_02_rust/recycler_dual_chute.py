"""Twin-output sorting recycler with dual scrap discharge chutes 1680x1160x1740 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#4C5E50")
STEEL = ("steel", "#3B4046")
CHUTE = ("brushed_steel", "#767E86")
LED = ("light", "#34E860")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1680, 1160, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_housing", 1560, 1040, 1200), *BODY), x=0, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("hopper_collar", 1380, 880, 380), *STEEL), x=0, z=1320))
    parts.append(s3d.at(s3d.material(s3d.wedge("chute_l", 360, 260, 220), *CHUTE), x=-320, y=-540, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("chute_r", 360, 260, 220), *CHUTE), x=320, y=-540, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 240, 70, 300), *STEEL), x=560, y=-550, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("power_led", 48, 20, 48), *LED), x=560, y=-594, z=840))
    return s3d.assembly("recycler_dual_chute", *parts)
