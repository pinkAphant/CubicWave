"""Glass snow globe on walnut base with miniature log cabin and pine tree (140x140x165 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
GLASS = ("glass", "#E8F6FA")
SNOW = ("snow", "#F7FAFC")
CABIN = ("oak", "#8C522B")
PINE = ("leaf", "#1F6130")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("globe_base", 120, 42, 102), *WALNUT))
        parts.append(s3d.at(s3d.material(s3d.cylinder("snow_mound", 90, 14), *SNOW), z=42))
        parts.append(s3d.at(s3d.material(s3d.sphere("glass_orb", 132), *GLASS), z=34))
    parts.append(s3d.at(s3d.material(s3d.box("mini_cabin", 38, 32, 26), *CABIN), x=-16, z=56))
    parts.append(s3d.at(s3d.material(s3d.box("mini_roof", 44, 36, 10), *SNOW), x=-16, z=82))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("mini_pine", 32, 54, 0), *PINE), x=22, z=56))
    return s3d.assembly("xmas_snow_globe_cabin", *parts)
