"""Stainless pump nacho-cheese dispenser with drip tray and front graphic."""
import sand3d as s3d

STEEL = ("brushed_steel", "#808890")
CHEESE = ("painted_metal", "#e8a428")
BLACK = ("painted_metal", "#22252a")


def build():
    parts = []
    # Drip tray at z=0..24
    tray = s3d.at(s3d.material(s3d.box("drip_tray", 240, 260, 24), *STEEL), z=0)
    parts.append(tray)

    # Main stainless reservoir body at z=24..280
    body = s3d.at(s3d.material(s3d.box("reservoir_body", 220, 240, 256), *STEEL), z=24)
    parts.append(body)

    # Front cheese graphic panel at y=-124 (overlapping body front y=-120)
    panel = s3d.at(s3d.material(s3d.box("front_cheese_graphic", 180, 12, 180), *CHEESE), y=-124, z=60)
    parts.append(panel)

    # Top nozzle block at z=280..340
    nozzle_block = s3d.at(s3d.material(s3d.box("top_nozzle_block", 140, 160, 60), *BLACK), z=280)
    parts.append(nozzle_block)

    return s3d.assembly("nacho_cheese_warmer", *parts)
