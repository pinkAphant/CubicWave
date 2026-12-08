"""Wooden plank stand displaying six assorted vintage hubcaps."""
import sand3d as s3d

PINE = ("pine", "#7E6242")
CHROME = ("chrome", "#CFD6DC")
DARK = ("steel", "#3A3E44")

WIDTH = 1120
DEPTH = 180
HEIGHT = 980


def build():
    parts = []
    # Wooden plank stand seated at z=0
    plank = s3d.at(s3d.material(s3d.box("pine_plank_stand", WIDTH, 48, HEIGHT), *PINE), y=60, z=0)
    parts.append(plank)

    # Six assorted vintage hubcaps seated on the plank (3 cols x 2 rows)
    with s3d.facets(12):
        for i in range(3):
            cx = -360 + i * 360
            for j in range(2):
                cz = 280 + j * 420
                cap = s3d.at(
                    s3d.material(s3d.cylinder(f"hubcap_{i}_{j}", 280, 24), *CHROME),
                    x=cx,
                    y=36,
                    z=cz,
                    rx=90,
                )
                parts.append(cap)
                dish = s3d.at(
                    s3d.material(s3d.cylinder(f"hubcap_dish_{i}_{j}", 160, 16), *DARK),
                    x=cx,
                    y=12,
                    z=cz,
                    rx=90,
                )
                parts.append(dish)

    return s3d.assembly("junkyard_hubcap_wall_cluster", *parts)
