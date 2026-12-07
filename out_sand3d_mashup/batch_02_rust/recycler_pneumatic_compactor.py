"""Pneumatic scrap bale compactor with pressure air tank and side door 1560x1140x1840 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#546058")
TANK = ("painted_metal", "#B83B2E")
STEEL = ("steel", "#3C4146")
LED = ("light", "#34E860")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1560, 1140, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_housing", 1440, 1020, 1300), *BODY), x=0, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("hopper_collar", 1260, 860, 380), *STEEL), x=0, z=1420))
    parts.append(s3d.at(s3d.material(s3d.wedge("output_chute", 440, 260, 240), *STEEL), x=0, y=-530, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 240, 70, 300), *STEEL), x=500, y=-540, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("power_led", 48, 20, 48), *LED), x=500, y=-584, z=840))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("air_tank", 360, 1080), *TANK), x=520, z=300))
    return s3d.assembly("recycler_pneumatic_compactor", *parts)
