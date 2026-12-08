"""Pocket-corner walnut caddy holding two blue chalk cubes and a brass moosehead bridge."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
CHALK_BLUE = ("ceramic", "#3878B8")
BRASS = ("brass", "#C49C42")


def build():
    parts = []
    # Open-top walnut caddy (160 x 90 x 44)
    caddy_outer = s3d.at(s3d.material(s3d.box("caddy_outer", 160, 90, 44), *WALNUT), z=0)
    caddy_cav = s3d.at(s3d.box("caddy_cav", 144, 74, 36), z=10)
    parts.append(s3d.cut(caddy_outer, caddy_cav))

    # Two blue ceramic chalk cubes resting inside the caddy
    with s3d.facets(4):
        parts.append(s3d.at(s3d.material(s3d.box("chalk_cube_1", 24, 24, 24), *CHALK_BLUE), x=-48, y=-12, z=10))
        parts.append(s3d.at(s3d.material(s3d.box("chalk_cube_2", 24, 24, 24), *CHALK_BLUE), x=-16, y=14, z=10))

    # Brass moosehead bridge resting on the caddy floor
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("moose_bridge", 28, 22), *BRASS), x=42, z=10))

    return s3d.assembly("pool_chalk_bridge_rest", *parts)
