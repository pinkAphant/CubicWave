"""Solar Ankh Scepter Staff 240x120x1750 mm seated at z=0."""
import sand3d as s3d

SHAFT = ("marble", "#E6E2D8")
GOLD = ("brass", "#E2B44C")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("staff_foot", 120, 140, 60), *GOLD), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("staff_shaft", 42, 1420), *SHAFT), z=140))
        for bz in (420, 860, 1280):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"band_{bz}", 56, 48), *GOLD), z=bz))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sun_disc", 240, 24), *GOLD), z=1510, rx=90))
        parts.append(s3d.at(s3d.material(s3d.torus("solar_loop", 180, 28), *LIGHT), z=1570, rx=90))
    return s3d.assembly("wizard_staff_sun_ankh", *parts)
