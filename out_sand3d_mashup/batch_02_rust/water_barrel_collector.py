"""Rain-barrel water collector with angled corrugated catch roof and spout 1120x1120x1860 mm."""
import sand3d as s3d

DRUM = ("plastic", "#2E5E8A")
ROOF = ("painted_metal", "#6E767E")
WOOD = ("pine", "#9E764A")
TAP = ("brass", "#C49C42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("cistern_base", 800, 800, 860), *WOOD), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rain_barrel", 720, 980), *DRUM), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("catch_roof", 1120, 1120, 44), *ROOF), z=1420, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("spigot", 64, 150, 64), *TAP), y=-400, z=280))
    return s3d.assembly("water_barrel_collector", *parts)
