"""Pastel ceramic frog-and-lilypad garden birdbath seated at z=0 (680x680x1080 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#A8E4CC")
LILYPAD = ("ceramic", "#7AC888")
WATER = ("water", "#6AC4E2")
FROG = ("ceramic", "#5CA842")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_foot", 420, 60), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_shaft", 220, 620), *CERAMIC), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("basin_collar", 320, 60), *CERAMIC), z=680))
        parts.append(s3d.at(s3d.material(s3d.tube("lilypad_basin", 680, 560, 140), *LILYPAD), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("basin_water", 560, 90), *WATER), z=770))
        parts.append(s3d.at(s3d.material(s3d.sphere("frog_body", 180), *FROG), x=180, z=860))
        parts.append(s3d.at(s3d.material(s3d.sphere("frog_head", 120), *FROG), x=180, z=960))
    return s3d.assembly("sd_spring_garden_swing_birdbath_bistro_corner", *parts)
