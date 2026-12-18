"""Elevated scrap-metal watch nest with angled pipe legs, plank deck, parapet, and ladder."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
PINE = ("pine", "#8B6C4A")
PARAPET = ("brushed_steel", "#888E94")


def build():
    parts = []
    with s3d.facets(12):
        for lx in (-700, 700):
            for ly in (-700, 700):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"pipe_leg_{lx}_{ly}", 64, 1600), *STEEL), x=lx, y=ly, z=0))
        for sx in (-700, 700):
            parts.append(s3d.at(s3d.material(s3d.box(f"strut_x_{sx}", 40, 1380, 40), *STEEL), x=sx, z=780))
        for sy in (-700, 700):
            parts.append(s3d.at(s3d.material(s3d.box(f"strut_y_{sy}", 1380, 40, 40), *STEEL), x=0, y=sy, z=780))

    deck = s3d.at(s3d.material(s3d.box("watch_deck", 1800, 1800, 60), *PINE), z=1600)
    parts.append(deck)

    parts.append(s3d.at(s3d.material(s3d.box("parapet_back", 1800, 40, 940), *PARAPET), y=880, z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_left", 40, 1720, 940), *PARAPET), x=-880, z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_right", 40, 1720, 940), *PARAPET), x=880, z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_front_l", 680, 40, 940), *PARAPET), x=-560, y=-880, z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_front_r", 680, 40, 940), *PARAPET), x=560, y=-880, z=1660))

    for rx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"ladder_rail_{rx}", 40, 40, 1660), *PINE), x=rx, y=-920, z=0))
    for rz in range(220, 1600, 280):
        parts.append(s3d.at(s3d.material(s3d.box(f"ladder_rung_{rz}", 640, 30, 30), *PINE), y=-920, z=rz))

    return s3d.assembly("scrap_fort_watch_nest", *parts)
