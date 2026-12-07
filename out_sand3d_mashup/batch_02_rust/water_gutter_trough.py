"""Sloped tin roof gutter trough feeding cylindrical steel reserve tank 1760x1140x1920 mm."""
import sand3d as s3d

WOOD = ("oak", "#8C643C")
ROOF = ("painted_metal", "#68727A")
TANK = ("steel", "#4C565E")
TAP = ("brass", "#C0963E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("cistern_base", 1440, 820, 860), *WOOD), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rain_barrel", 720, 980), *TANK), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("catch_roof", 1760, 1140, 44), *ROOF), z=1420, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("spigot", 64, 150, 64), *TAP), y=-410, z=280))
    return s3d.assembly("water_gutter_trough", *parts)
