"""Stylized festival water-refill trough with 4 gooseneck bottle spouts and drainage grate."""
import sand3d as s3d

WIDTH = 1850
DEPTH = 950
HEIGHT = 2150

BLUE = ("painted_metal", "#2898D8")
STEEL = ("steel", "#C8D0D8")
DARK = ("steel", "#2B3038")


def build():
    parts = []
    # Base plinth & trough body (1850 x 950 x 920)
    parts.append(s3d.at(s3d.material(s3d.box("plinth_base", WIDTH, DEPTH, 120), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("trough_body", WIDTH, DEPTH, 800), *BLUE), z=120))
    # 4 gooseneck steel bottle spouts on rear manifold
    with s3d.facets(8):
        for i in range(4):
            sx = -600 + i * 400
            parts.append(s3d.at(s3d.material(s3d.box(f"spout_manifold_{i}", 60, 60, 1100), *STEEL), x=sx, y=320, z=920))
            parts.append(s3d.at(s3d.material(s3d.box(f"spout_gooseneck_{i}", 44, 220, 44), *STEEL), x=sx, y=220, z=1960))
            parts.append(s3d.at(s3d.material(s3d.box(f"spout_nozzle_{i}", 36, 36, 90), *STEEL), x=sx, y=120, z=1890))
        # Front drainage grate bar
        parts.append(s3d.at(s3d.material(s3d.box("drain_grate", WIDTH - 120, 80, 24), *STEEL), y=-380, z=920))
    # Overhead header signboard (z = 2150)
    parts.append(s3d.at(s3d.material(s3d.box("header_sign", WIDTH - 100, 120, 220), *BLUE), y=320, z=1930))
    return s3d.assembly("ev_festival_booth_hydration_water_station", *parts)
