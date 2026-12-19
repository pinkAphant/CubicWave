"""Tavern Bread & Cheese Board 520x360x180 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#8C623A")
DOUGH = ("sand", "#C89454")
CHEESE = ("plastic", "#F0C848")
STEEL = ("brushed_steel", "#C4CCD2")


def build():
    parts = []
    with s3d.facets(10):
        paddle = s3d.extrude("paddle_board", s3d.ellipse(400, 320), 24)
        handle = s3d.at(s3d.box("paddle_handle", 120, 48, 20), x=220, z=2)
        parts += [s3d.material(paddle, *OAK), s3d.material(handle, *OAK)]
        loaf = s3d.at(s3d.sphere("round_loaf", 200), x=-60, z=24)
        parts.append(s3d.material(loaf, *DOUGH))
        wedge = s3d.at(s3d.wedge("cheese_wedge", 140, 120, 90, top=20), x=110, y=-40, z=24)
        parts.append(s3d.material(wedge, *CHEESE))
        blade = s3d.at(s3d.box("knife_blade", 150, 28, 8), x=60, y=110, z=24)
        grip = s3d.at(s3d.box("knife_grip", 90, 24, 16), x=175, y=110, z=24)
        parts += [s3d.material(blade, *STEEL), s3d.material(grip, *OAK)]
    return s3d.assembly("tavern_bread_cheese_board", *parts)
