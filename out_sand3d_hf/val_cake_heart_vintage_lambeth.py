import sand3d as s3d

WIDTH = 240
DEPTH = 230
HEIGHT = 165
WHITE = ("ceramic", "#faf7f2")
PINK = ("snow", "#fbcfe8")
RED = ("plastic", "#dc2626")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_foot", 150, 12), *WHITE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("pedestal_stem", 54, 45, d2=32), *WHITE), z=12))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_plate", 240, 230, 12), *WHITE), z=57))
    heart = [(0, -115), (-70, -30), (-90, 50), (-70, 100), (-35, 112), (0, 70), (35, 112), (70, 100), (90, 50), (70, -30)]
    cake = s3d.extrude("heart_cake", s3d.poly(heart), 76)
    parts.append(s3d.at(s3d.material(cake, *PINK), z=69))
    icing = s3d.extrude("heart_frosting_cap", s3d.poly([(x * 0.96, y * 0.96) for x, y in heart]), 10)
    parts.append(s3d.at(s3d.material(icing, *WHITE), z=145))
    for i, (x, y) in enumerate([(-55, 40), (-20, 58), (20, 58), (55, 40)]):
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"maraschino_cherry_{i}", 16, 10), *RED), x=x, y=y, z=155))
    for i, x in enumerate([-48, -16, 16, 48]):
        parts.append(s3d.at(s3d.material(s3d.box(f"lambeth_piped_frill_{i}", 20, 10, 12), *WHITE), x=x, y=-55, z=135))
    return s3d.assembly("val_cake_heart_vintage_lambeth", *parts)
