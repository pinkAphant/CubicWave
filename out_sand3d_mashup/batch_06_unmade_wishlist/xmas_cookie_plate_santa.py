"""Ceramic holiday cookie plate with iced sugar cookies and a tall glass of milk (260x260x135 mm)."""
import sand3d as s3d

PLATE = ("ceramic", "#F6F3EC")
COOKIE = ("oak", "#C68B49")
RED = ("glossy_plastic", "#D42626")
GREEN = ("glossy_plastic", "#21853C")
GLASS = ("glass", "#E6F4F8")
MILK = ("snow", "#FAF9F5")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("cookie_plate", 220, 18, 256), *PLATE))
        for i, (cx, cy, mat) in enumerate(((-54, -20, RED), (-10, 48, GREEN), (18, -48, RED), (-58, 36, GREEN))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cookie_{i}", 46, 10), *COOKIE), x=cx, y=cy, z=18))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"icing_{i}", 34, 4), *mat), x=cx, y=cy, z=28))
        parts.append(s3d.at(s3d.material(s3d.cylinder("milk_glass", 66, 115), *GLASS), x=64, y=10, z=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("milk_fill", 58, 86), *MILK), x=64, y=10, z=24))
    return s3d.assembly("xmas_cookie_plate_santa", *parts)
