"""Stylized low-poly mahogany trophy cabinet with glass doors and 6 trophies."""
import sand3d as s3d

WALNUT = ("walnut", "#58321E")
GLASS = ("glass", "#A8D0E4")
BRASS = ("brass", "#D8AE42")

WIDTH = 1600
DEPTH = 480
HEIGHT = 2100


def build():
    parts = []
    # Crown-molded walnut cabinet (open front)
    back = s3d.at(s3d.material(s3d.box("cabinet_back", WIDTH, 40, HEIGHT), *WALNUT), y=220, z=0)
    left = s3d.at(s3d.material(s3d.box("cabinet_left", 40, DEPTH, HEIGHT), *WALNUT), x=-780, z=0)
    right = s3d.at(s3d.material(s3d.box("cabinet_right", 40, DEPTH, HEIGHT), *WALNUT), x=780, z=0)
    bot = s3d.at(s3d.material(s3d.box("cabinet_bottom", 1520, DEPTH, 60), *WALNUT), z=0)
    top = s3d.at(s3d.material(s3d.box("cabinet_top", 1520, DEPTH, 60), *WALNUT), z=2040)
    crown = s3d.at(s3d.material(s3d.box("crown_molding", WIDTH, DEPTH, 40), *WALNUT), z=2060)
    parts.extend([back, left, right, bot, top, crown])

    # 4 interior glass shelves
    for i in range(4):
        sz = 420 + i * 400
        shelf = s3d.at(s3d.material(s3d.box(f"glass_shelf_{i}", 1520, 400, 16), *GLASS), z=sz)
        parts.append(shelf)

    # Front glass doors (2 panels)
    for i, dx in enumerate([-380, 380]):
        door = s3d.at(s3d.material(s3d.box(f"glass_door_{i}", 740, 16, 1960), *GLASS), x=dx, y=-220, z=60)
        parts.append(door)

    # 6 brass trophy cups (3 per shelf on shelves 0 and 2)
    with s3d.facets(8):
        for i in range(6):
            sx = -480 + (i % 3) * 480
            sz = 436 if i < 3 else 1236
            cup = s3d.at(s3d.material(s3d.cone(f"trophy_cup_{i}", 120, 180, d2=40), *BRASS), x=sx, y=-20, z=sz)
            parts.append(cup)

    return s3d.assembly("ev_trophy_case_mahogany_glass_case", *parts)
