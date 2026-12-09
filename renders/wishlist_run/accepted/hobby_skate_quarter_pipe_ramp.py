"""Plywood backyard skate quarter-pipe ramp with steel coping (1220x1400x920 mm)."""
import sand3d as s3d

PINE = ("pine", "#C6935A")
OAK = ("oak", "#8C522B")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    # Side oak walls (120 thick)
    for sx in (-550, 550):
        parts.append(s3d.at(s3d.material(s3d.box(f"wall_{sx}", 120, 1400, 920), *OAK), x=sx, z=0))
    # Rear platform deck
    parts.append(s3d.at(s3d.material(s3d.box("platform_deck", 980, 400, 60), *PINE), y=500, z=860))
    # Curved transition deck built from 12 stepped planks
    for i in range(12):
        t = i / 11.0
        y = -700 + t * 1000
        z = 30 + 830 * (t * t)
        parts.append(s3d.at(s3d.material(s3d.box(f"transition_{i}", 980, 120, 40), *PINE), y=y, z=z))
    # Chrome coping pipe along the top edge
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("coping_pipe", 40, 1220), *CHROME), x=-610, y=480, z=900, ry=90))
    return s3d.assembly("hobby_skate_quarter_pipe_ramp", *parts)
