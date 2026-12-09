"""Compact cold-spark stage fountain cube with top emission cone and DMX display."""
import sand3d as s3d

BODY = ("painted_metal", "#20242A")
STEEL = ("steel", "#B8C0C8")
DMX = ("light", "#FFAA2B")
SPARK = ("light", "#FFF2CC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("fountain_base", 420, 420, 240), *BODY), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("emission_cone", 220, 280, d2=48), *STEEL), z=240))
        parts.append(s3d.at(s3d.material(s3d.sphere("spark_core", 64), *SPARK), z=456))
    parts.append(s3d.at(s3d.material(s3d.box("dmx_display", 180, 24, 64), *DMX), y=-212, z=120))
    return s3d.assembly("ev_laser_fx_sparkler_fountain_box", *parts)
