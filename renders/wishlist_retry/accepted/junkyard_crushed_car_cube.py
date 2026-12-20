"""Hydraulic-baled crushed car scrap cube with exposed bumper and tire."""
import sand3d as s3d

RUST = ("painted_metal", "#744A36")
SLATE = ("painted_metal", "#4E5862")
STEEL = ("steel", "#383C42")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Folded sheetmetal baled block seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("baled_block_lower", 1420, 1280, 480), *RUST), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("baled_block_upper", 1360, 1220, 480), *SLATE), z=480))
    # Exposed steel bumper edge
    parts.append(s3d.at(s3d.material(s3d.box("bumper_edge", 1480, 60, 120), *STEEL), y=-640, z=120))
    # Crushed rubber tire wedged on top
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("crushed_tire", 420, 140), *RUBBER), x=240, y=120, z=960, rx=90))
    return s3d.assembly("junkyard_crushed_car_cube", *parts)
