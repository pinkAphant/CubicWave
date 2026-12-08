"""Hydraulic-baled crushed car scrap cube with exposed bumper and tire."""
import sand3d as s3d

RUST = ("painted_metal", "#744A36")
SLATE = ("painted_metal", "#4E5862")
STEEL = ("steel", "#383C42")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Base baled scrap block seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("baled_base", 1420, 1280, 420), *RUST), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("baled_mid", 1380, 1240, 320), *SLATE), x=10, y=10, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("baled_top", 1320, 1180, 220), *RUST), x=-15, y=-15, z=740))
    # Exposed steel bumper edge
    parts.append(s3d.at(s3d.material(s3d.box("bumper_edge", 1480, 60, 80), *STEEL), y=-650, z=120))
    # Crushed rubber tire wedged on side
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crushed_tire", 420, 160), *RUBBER), x=720, y=120, z=240, ry=90))
    return s3d.assembly("junkyard_crushed_car_cube", *parts)
