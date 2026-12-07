"""Iced gingerbread cottage with pitched roof, candy-cane pillars, and gumdrops (300x260x280 mm)."""
import sand3d as s3d

GINGER = ("oak", "#9C5B2D")
ICING = ("snow", "#F7F4EC")
RED = ("glossy_plastic", "#D92626")
GREEN = ("glossy_plastic", "#248A3D")
YELLOW = ("light", "#FFE169")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("snow_base", 300, 260, 18), *ICING), 4),
        s3d.at(s3d.material(s3d.box("cottage_walls", 220, 180, 130), *GINGER), z=18),
        s3d.at(s3d.material(s3d.box("roof_left", 150, 210, 18), *ICING), x=-58, z=142, ry=38),
        s3d.at(s3d.material(s3d.box("roof_right", 150, 210, 18), *ICING), x=58, z=142, ry=-38),
        s3d.at(s3d.material(s3d.box("chimney", 38, 38, 75), *GINGER), x=52, y=-42, z=185),
        s3d.at(s3d.material(s3d.box("front_door", 44, 14, 78), *RED), y=-90, z=18),
        s3d.at(s3d.material(s3d.box("window_l", 34, 14, 34), *YELLOW), x=-64, y=-90, z=70),
        s3d.at(s3d.material(s3d.box("window_r", 34, 14, 34), *YELLOW), x=64, y=-90, z=70),
    ]
    with s3d.facets(8):
        for i, gx in enumerate((-90, -45, 0, 45, 90)):
            mat = RED if i % 2 == 0 else GREEN
            parts.append(s3d.at(s3d.material(s3d.sphere(f"gumdrop_{i}", 22), *mat), x=gx, y=-96, z=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pillar_l", 20, 128), *RED), x=-112, y=-92, z=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pillar_r", 20, 128), *RED), x=112, y=-92, z=18))
    return s3d.assembly("xmas_gingerbread_house", *parts)
