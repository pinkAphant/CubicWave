"""Sleek anodized cylindrical vape pen with glass oil cartridge and gold mouthpiece (16x16x118 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#2A2E36")
GLASS = ("glass", "#E6F4FA")
OIL = ("glass", "#D99B26")
GOLD = ("brass", "#E0B43E")
LED = ("light", "#48E89E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("pen_battery", 15, 68), *ALU))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pen_collar", 15, 8), *GOLD), z=68))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oil_tank", 14, 24), *GLASS), z=76))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oil_core", 10, 20), *OIL), z=78))
        parts.append(s3d.at(s3d.material(s3d.cone("mouthpiece", 14, 18, 8), *GOLD), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("fire_btn", 4, 4, 8), *LED), y=-7, z=48))
    return s3d.assembly("smoke_vape_pen_slim", *parts)
