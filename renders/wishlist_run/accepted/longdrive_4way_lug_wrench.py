"""Forged 4-way cross lug wrench with four hexagonal socket heads."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
STEEL = ("brushed_steel", "#9AA4AE")


def build():
    parts = []
    # Central forged cross hub seated at z=0
    hub = s3d.at(s3d.material(s3d.box("cross_hub", 96, 96, 45), *CHROME), z=0)
    parts.append(hub)

    # Crossed steel bars along X and Y
    bar_x = s3d.at(s3d.material(s3d.box("cross_bar_x", 420, 32, 24), *STEEL), z=10)
    bar_y = s3d.at(s3d.material(s3d.box("cross_bar_y", 32, 420, 24), *STEEL), z=10)
    parts.extend([bar_x, bar_y])

    # Four different hexagonal socket heads at bar ends (spanning 420x420)
    with s3d.facets(6):
        for name, hx, hy, d, h in [
            ("socket_head_1", 192, 0, 36, 45),
            ("socket_head_2", -192, 0, 32, 40),
            ("socket_head_3", 0, 192, 34, 42),
            ("socket_head_4", 0, -192, 30, 38),
        ]:
            head = s3d.at(s3d.material(s3d.cylinder(name, d, h), *CHROME), x=hx, y=hy, z=0)
            parts.append(head)

    return s3d.assembly("longdrive_4way_lug_wrench", *parts)
