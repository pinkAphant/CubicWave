"""Classic Rust monument yellow-and-steel box recycler with top hopper and side chute 1420x1180x1680 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#C6982A")
STEEL = ("steel", "#3D4248")
CHUTE = ("brushed_steel", "#707880")
LED = ("light", "#34E860")
DARK = ("steel", "#26292D")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1420, 1180, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_housing", 1300, 1060, 1140), *BODY), x=0, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("hopper_collar", 1120, 900, 380), *STEEL), x=0, z=1260))
    parts.append(s3d.at(s3d.material(s3d.wedge("output_chute", 440, 260, 240), *CHUTE), x=0, y=-550, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 240, 70, 300), *STEEL), x=430, y=-560, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("power_led", 48, 20, 48), *LED), x=430, y=-604, z=840))
    return s3d.assembly("recycler_monument_box", *parts)
