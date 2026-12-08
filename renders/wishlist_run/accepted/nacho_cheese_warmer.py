"""Stainless pump nacho-cheese dispenser with drip tray and front graphic."""
import sand3d as s3d

STEEL = ("brushed_steel", "#808890")
CHEESE = ("painted_metal", "#e8a428")
RUBBER = ("rubber", "#24262a")

WIDTH = 240
DEPTH = 260
HEIGHT = 340


def build():
    parts = []
    # Lower drip tray (240 x 260 x 24 at z=0)
    tray = s3d.at(s3d.material(s3d.box("drip_tray", WIDTH, DEPTH, 24), *STEEL), z=0)
    tray_grate = s3d.at(s3d.material(s3d.box("tray_grate", WIDTH - 24, DEPTH - 24, 10), *RUBBER), z=24)
    parts.extend([tray, tray_grate])

    # Rear insulated reservoir column (240 x 140 x 296 at z=24 -> 320)
    reservoir = s3d.at(s3d.material(s3d.box("reservoir_column", WIDTH, 140, 296), *STEEL), y=60, z=24)
    # Front painted_metal (#e8a428) graphic panel (220 x 16 x 220 at y=-68, z=44)
    front_panel = s3d.at(s3d.material(s3d.box("cheese_graphic_panel", 220, 16, 220), *CHEESE), y=-18, z=44)
    parts.extend([reservoir, front_panel])

    # Overhanging top nozzle head (240 x 120 x 20 at z=320 -> 340)
    nozzle_head = s3d.at(s3d.material(s3d.box("nozzle_head", WIDTH, 120, 20), *STEEL), y=-70, z=320)
    # Downward pump nozzle spout (36 x 36 x 40 at y=-100, z=280)
    nozzle_spout = s3d.at(s3d.material(s3d.box("pump_nozzle_spout", 36, 36, 40), *STEEL), y=-100, z=280)
    parts.extend([nozzle_head, nozzle_spout])

    return s3d.assembly("nacho_cheese_warmer", *parts)
