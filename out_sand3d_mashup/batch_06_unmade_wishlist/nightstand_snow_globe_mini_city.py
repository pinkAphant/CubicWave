"""Mini glass snow globe on brushed silver base enclosing a tiny city skyline (85x85x105 mm)."""
import sand3d as s3d

SILVER = ("chrome", "#D4DAE0")
GLASS = ("glass", "#E6F4FA")
CITY = ("aluminium", "#7A8490")
SNOW = ("snow", "#F6F8FA")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("mini_globe_base", 68, 26), *SILVER))
        parts.append(s3d.at(s3d.material(s3d.cylinder("city_pad", 54, 8), *SNOW), z=26))
        parts.append(s3d.at(s3d.material(s3d.sphere("mini_globe_orb", 80), *GLASS), z=22))
    for i, (tx, ty, th) in enumerate(((-14, -8, 34), (0, 8, 46), (16, -4, 28))):
        parts.append(s3d.at(s3d.material(s3d.box(f"tower_{i}", 12, 12, th), *CITY), x=tx, y=ty, z=34))
    return s3d.assembly("nightstand_snow_globe_mini_city", *parts)
