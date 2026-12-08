"""Triple Tournament Archery Butt 2200x640x1520 mm seated at z=0: pine timber beam frame holding three side-by-side circular sand targets with arrows stuck in bullseyes."""
import sand3d as s3d

PINE = ("pine", "#8E6840")
SAND = ("sand", "#D4B878")
RED = ("painted_metal", "#C82E28")
WHITE = ("painted_metal", "#F0EAE0")
BLACK = ("painted_metal", "#222428")
STEEL = ("brushed_steel", "#AEB6BE")


def build():
    parts = []
    # Timber beam frame: two end posts + top crossbeam + bottom sill
    for sx in (-1060, 1060):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_post_{sx}", 80, 80, 1520), *PINE), x=sx, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_crossbeam", 2200, 80, 90), *PINE), x=0, y=0, z=1430))
    parts.append(s3d.at(s3d.material(s3d.box("bottom_sill", 2200, 80, 90), *PINE), x=0, y=0, z=0))

    # Three side-by-side circular sand targets with red/white rings and stuck arrows
    with s3d.facets(10):
        for i, tx in enumerate((-700, 0, 700)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"target_disc_{i}", 560, 60), *SAND), x=tx, y=-40, z=760, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"target_ring_{i}", 360, 16), *RED), x=tx, y=-96, z=760, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"target_bull_{i}", 140, 24), *WHITE), x=tx, y=-110, z=760, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"arrow_shaft_{i}", 14, 420), *BLACK), x=tx, y=-118, z=760, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cone(f"arrow_head_{i}", 28, 60, d2=8), *STEEL), x=tx, y=-118, z=760, rx=-90))

    return s3d.assembly("training_triple_tournament_butt", *parts)
