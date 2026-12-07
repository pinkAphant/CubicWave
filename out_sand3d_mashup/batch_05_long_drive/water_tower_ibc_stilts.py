"""Makeshift wasteland gravity water tower: caged 1000L IBC plastic tote on pipe stilts (1350x1350x2950 mm)."""
import sand3d as s3d

HDPE = ("plastic", "#DCD8CC")
CAGE = ("brushed_steel", "#969CA2")
STILTS = ("steel", "#5E402E")
VALVE = ("plastic", "#B82E26")


def build():
    parts = []
    # 4 welded pipe stilts + diagonal braces
    for sx in (-560, 560):
        for sy in (-560, 560):
            parts.append(s3d.at(s3d.material(s3d.box(f"stilt_{sx}_{sy}", 85, 85, 1750), *STILTS), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame", 1280, 1280, 90), *STILTS), z=1750))
    # Translucent 1000L IBC cube
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("ibc_cube", 1040, 1140, 1020), *HDPE), 45), z=1840))
    # Galvanized tubular outer cage bars
    for cz in (1980, 2320, 2660):
        parts.append(s3d.at(s3d.material(s3d.box(f"cf_{cz}", 1100, 22, 22), *CAGE), y=-590, z=cz))
        parts.append(s3d.at(s3d.material(s3d.box(f"cb_{cz}", 1100, 22, 22), *CAGE), y=590, z=cz))
        parts.append(s3d.at(s3d.material(s3d.box(f"cl_{cz}", 22, 1200, 22), *CAGE), x=-540, z=cz))
        parts.append(s3d.at(s3d.material(s3d.box(f"cr_{cz}", 22, 1200, 22), *CAGE), x=540, z=cz))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_cap", 220, 75), *VALVE), z=2860))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tap", 68, 160), *VALVE), y=-620, z=1940, rx=90))
    asm = s3d.assembly("water_tower_ibc_stilts", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
