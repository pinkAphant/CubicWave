"""Clear glass bubble sphere with rose fabric heart and LED wire on brass stand."""
import sand3d as s3d

BRASS = ("brass", "#C99A3B")
GLASS = ("glass", "#E8F4FA")
ROSE = ("fabric", "#C81E38")
LED = ("light", "#FFE4A8")

WIDTH = 480
DEPTH = 480
HEIGHT = 1550


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("brass_floor_base", 240, 24), *BRASS), z=0)
        rod = s3d.at(s3d.material(s3d.cylinder("brass_floor_rod", 24, 1020), *BRASS), z=24)
        parts.extend([base, rod])

        # Clear glass outer bubble sphere (d=480, z=1040..1520)
        outer_bubble = s3d.at(
            s3d.material(s3d.sphere("clear_glass_bubble", WIDTH), *GLASS),
            z=HEIGHT - WIDTH,
        )
        parts.append(outer_bubble)

        # Rose fabric heart and glowing LED wire inside
        with s3d.facets(6):
            rose_heart = s3d.at(
                s3d.material(s3d.sphere("rose_fabric_heart", 220), *ROSE),
                z=1180,
            )
            led_wire = s3d.at(
                s3d.material(s3d.sphere("led_light_core", 110), *LED),
                z=1235,
            )
            parts.extend([rose_heart, led_wire])

    return s3d.assembly("sd_balloon_bouquet_clear_bobo_rose_orb", *parts)
