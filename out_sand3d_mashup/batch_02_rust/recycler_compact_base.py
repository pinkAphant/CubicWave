"""Compact indoor base scrap shredder on vibration-damped rubber feet 980x880x1340 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#68727A")
STEEL = ("steel", "#363B40")
FOOT = ("rubber", "#242629")
LED = ("light", "#38EE68")


def build():
    parts = []
    for sx in (-400, 400):
        for sy in (-350, 350):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}_{sy}", 110, 110, 80), *FOOT), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_housing", 860, 760, 840), *BODY), x=0, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("hopper_collar", 680, 600, 380), *STEEL), x=0, z=920))
    parts.append(s3d.at(s3d.material(s3d.wedge("output_chute", 440, 260, 240), *STEEL), x=0, y=-400, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 240, 70, 300), *STEEL), x=210, y=-410, z=600))
    parts.append(s3d.at(s3d.material(s3d.box("power_led", 48, 20, 48), *LED), x=210, y=-454, z=800))
    return s3d.assembly("recycler_compact_base", *parts)
