"""Brass-arch candle warmer lamp over a scented jar candle."""
import sand3d as s3d

MARBLE = ("marble", "#F0EDE6")
BRASS = ("brass", "#E0B43E")
LIGHT = ("light", "#FFE680")
GLASS = ("glass", "#E6F4FA")
WAX = ("ceramic", "#F7F2E8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("marble_base", 160, 24), *MARBLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("candle_jar", 96, 110), *GLASS), x=-32, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("candle_wax", 84, 76), *WAX), x=-32, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gooseneck_post", 22, 286), *BRASS), x=48, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("gooseneck_arch", 108, 22, 22), *BRASS), x=0, z=288))
    parts.append(s3d.at(s3d.material(s3d.cone("halogen_hood", 96, 56, d2=32), *LIGHT), x=-32, z=234))
    return s3d.assembly("cozy_candle_warmer_lamp_marble", *parts)
