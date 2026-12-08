"""Wheeled witch-doctor specimen cart with six glowing jars."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
RUBBER = ("rubber", "#1D2024")
OAK = ("oak", "#5C3B24")
GLASS = ("glass", "#9CF2D4")
GLOW = ("light", "#64FF82")

WIDTH = 860
DEPTH = 480
HEIGHT = 960


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 80, 40), *RUBBER), x=sx * 360, y=sy * 180, z=0))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"upright_{sx}_{sy}", 32, 840), *STEEL), x=sx * 360, y=sy * 180, z=80))
    for z in (220, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"oak_tray_{z}", WIDTH, DEPTH, 40), *OAK), z=z))
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"tray_rail_{z}_{sx}", 24, DEPTH, 60), *STEEL), x=sx * 418, z=z + 40))
    with s3d.facets(6):
        for i, (x, y) in enumerate(((-240, -80), (0, -80), (240, -80), (-240, 80), (0, 80), (240, 80))):
            for z in (260, 660):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"jar_{i}_{z}", 120, 180), *GLASS), x=x, y=y, z=z))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"glow_{i}_{z}", 70, 100), *GLOW), x=x, y=y, z=z + 20))
    return s3d.assembly("sd_potion_apothecary_specimen_jar_cart", *parts)
