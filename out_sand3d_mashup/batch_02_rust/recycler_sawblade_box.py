"""Rotary sawblade shredder box with twin toothed grinder shafts 1480x1120x1520 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#7C422B")
STEEL = ("steel", "#3A3F45")
BLADE = ("chrome", "#BCC4CC")
LED = ("light", "#FF5428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1480, 1120, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_housing", 1360, 1000, 980), *BODY), x=0, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("hopper_collar", 1180, 840, 380), *STEEL), x=0, z=1100))
    parts.append(s3d.at(s3d.material(s3d.wedge("output_chute", 440, 260, 240), *STEEL), x=0, y=-520, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 240, 70, 300), *STEEL), x=460, y=-530, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("power_led", 48, 20, 48), *LED), x=460, y=-574, z=840))
    with s3d.facets(10):
        for sx in (-180, 180):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"roller_{sx}", 240, 780), *BLADE), x=sx, y=-390, z=1200, rx=-90))
    return s3d.assembly("recycler_sawblade_box", *parts)
