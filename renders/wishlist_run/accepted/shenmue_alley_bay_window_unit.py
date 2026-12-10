"""Shenmue PS2-style lantern_alley bay window unit seated at z=0."""
import sand3d as s3d

MAHOGANY = ("walnut", "#5C241C")
AMBER_GLASS = ("glass", "#E8A838")
TERRACOTTA = ("ceramic", "#9C4228")
PINE = ("pine", "#C89B62")

WIDTH = 1400
DEPTH = 500
HEIGHT = 1350


def build():
    parts = []
    # Lower mahogany wall apron (z=0..420)
    apron = s3d.at(s3d.material(s3d.box("bay_apron", WIDTH, DEPTH, 420), *MAHOGANY), z=0)
    # Projecting wooden bay window sill (z=420..480)
    sill = s3d.at(s3d.material(s3d.box("bay_sill", WIDTH, DEPTH + 120, 60), *MAHOGANY), z=420)
    # Amber glass pane (z=480..1180)
    glass = s3d.at(s3d.material(s3d.box("bay_glass", WIDTH - 120, 24, 700), *AMBER_GLASS), z=480)
    # Vertical mahogany mullions
    for mx in (-WIDTH // 2 + 40, -240, 240, WIDTH // 2 - 40):
        mullion = s3d.at(s3d.material(s3d.box(f"mullion_{mx}", 60, 60, 700), *MAHOGANY), x=mx, z=480)
        parts.append(mullion)
    # Top lintel (z=1180..1240)
    lintel = s3d.at(s3d.material(s3d.box("bay_lintel", WIDTH, DEPTH, 60), *MAHOGANY), z=1180)
    # Tiled mini-roof (z=1240..1350)
    roof = s3d.at(s3d.material(s3d.box("bay_roof", WIDTH + 40, DEPTH + 140, 110), *TERRACOTTA), z=1240)
    # Planter box on sill
    planter = s3d.at(s3d.material(s3d.box("sill_planter", 420, 140, 120), *PINE), y=-(DEPTH // 2 + 20), z=480)
    parts.extend([apron, sill, glass, lintel, roof, planter])
    return s3d.assembly("shenmue_alley_bay_window_unit", *parts)
