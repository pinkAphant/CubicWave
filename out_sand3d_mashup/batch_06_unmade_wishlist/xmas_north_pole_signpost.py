"""Snow-capped candy-striped North Pole signpost with directional signs and lantern (220x120x450 mm)."""
import sand3d as s3d

SNOW = ("snow", "#F4F8FB")
RED = ("glossy_plastic", "#D42626")
WHITE = ("glossy_plastic", "#F6F6F2")
WOOD = ("oak", "#8C522B")
GLOW = ("light", "#FFE169")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("snow_mound", 150, 24), *SNOW))
        for i in range(9):
            mat = RED if i % 2 == 0 else WHITE
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pole_seg_{i}", 26, 42), *mat), z=24 + i * 42))
        parts.append(s3d.at(s3d.material(s3d.sphere("pole_finial", 42), *SNOW), z=402))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("sign_1", 150, 14, 34), *WOOD), 2), x=32, z=320, rz=8))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("sign_2", 140, 14, 34), *RED), 2), x=-28, z=272, rz=-10))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_arm", 54, 10, 10), *WOOD), x=32, z=380))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_glow", 24, 34), *GLOW), x=54, z=346))
    return s3d.assembly("xmas_north_pole_signpost", *parts)
