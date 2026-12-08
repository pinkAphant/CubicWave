"""Compact steel privacy dressing cube draped on 4 sides with blackout curtains."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
FABRIC = ("fabric", "#1E2228")
TRIM = ("painted_metal", "#C8CDD2")

WIDTH = 1350
DEPTH = 1350
HEIGHT = 2250


def build():
    parts = []
    # 4 corner steel posts (1350 x 1350 footprint)
    for name, px, py in [
        ("post_fl", -650, -650),
        ("post_fr", 650, -650),
        ("post_bl", -650, 650),
        ("post_br", 650, 650),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 50, 50, HEIGHT), *STEEL), x=px, y=py, z=0))

    # Top perimeter rails at z=2200..2250
    parts.append(s3d.at(s3d.material(s3d.box("rail_front", WIDTH, 50, 50), *STEEL), y=-650, z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("rail_back", WIDTH, 50, 50), *STEEL), y=650, z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("rail_left", 50, DEPTH - 100, 50), *STEEL), x=-650, z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("rail_right", 50, DEPTH - 100, 50), *STEEL), x=650, z=2200))

    # Blackout fabric curtains on 3 sides (front open for entry)
    parts.append(s3d.at(s3d.material(s3d.box("curtain_back", WIDTH - 100, 20, 2100), *FABRIC), y=650, z=50))
    parts.append(s3d.at(s3d.material(s3d.box("curtain_left", 20, DEPTH - 100, 2100), *FABRIC), x=-650, z=50))
    parts.append(s3d.at(s3d.material(s3d.box("curtain_right", 20, DEPTH - 100, 2100), *FABRIC), x=650, z=50))

    # Front valance header
    parts.append(s3d.at(s3d.material(s3d.box("front_valance", WIDTH - 100, 20, 220), *FABRIC), y=-650, z=2030))

    return s3d.assembly("ev_canopy_tent_quick_change_booth", *parts)
