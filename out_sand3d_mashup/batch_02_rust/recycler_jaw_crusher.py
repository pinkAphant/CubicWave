"""Heavy-duty jaw crusher recycler with exposed flywheel and belt guard 1640x1240x1760 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#B87A2A")
STEEL = ("steel", "#3C4147")
WHEEL = ("painted_metal", "#8C3628")
LED = ("light", "#FF4238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1640, 1240, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_housing", 1520, 1120, 1220), *BODY), x=0, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("hopper_collar", 1340, 960, 380), *STEEL), x=0, z=1340))
    parts.append(s3d.at(s3d.material(s3d.wedge("output_chute", 440, 260, 240), *STEEL), x=0, y=-580, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 240, 70, 300), *STEEL), x=540, y=-590, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("power_led", 48, 20, 48), *LED), x=540, y=-634, z=840))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flywheel", 680, 110), *WHEEL), x=780, z=620, ry=90))
    return s3d.assembly("recycler_jaw_crusher", *parts)
