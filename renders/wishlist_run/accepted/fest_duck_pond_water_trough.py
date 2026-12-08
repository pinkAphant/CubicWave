"""Circular carnival lucky-duck floating pond pool with 12 rubber ducks."""
import math
import sand3d as s3d

WIDTH = 1500
DEPTH = 1100
HEIGHT = 860
WALL_H = 420
WALL_T = 40

SKY_BLUE = ("painted_metal", "#38BDF8")
WATER_BLUE = ("glass", "#BAE6FD")
DUCK_YELLOW = ("plastic", "#FACC15")
DUCK_ORANGE = ("plastic", "#F97316")


def build():
    parts = []
    # Circular scalloped wading trough seated at z=0
    with s3d.facets(8):
        trough_outer = s3d.at(
            s3d.material(s3d.cylinder("pond_trough_outer", WIDTH, WALL_H), *SKY_BLUE),
            z=0,
        )
        trough_cut = s3d.at(
            s3d.cylinder("pond_trough_cut", WIDTH - 2 * WALL_T, WALL_H),
            z=40,
        )
        trough = s3d.cut(trough_outer, trough_cut)
        parts.append(trough)

        # Water surface inside trough
        water = s3d.at(
            s3d.material(s3d.cylinder("pond_water_surface", WIDTH - 2 * WALL_T - 8, 280), *WATER_BLUE),
            z=40,
        )
        parts.append(water)

    # 12 floating numbered rubber ducks (6 on inner ring, 6 on outer ring)
    with s3d.facets(6):
        for i in range(12):
            angle = (i * 30) * (math.pi / 180.0)
            if i % 2 == 0:
                rx = 420
                ry = 300
            else:
                rx = 220
                ry = 150
            dx = int(rx * math.cos(angle))
            dy = int(ry * math.sin(angle))
            duck_body = s3d.at(
                s3d.material(s3d.sphere(f"rubber_duck_{i}", 110), *DUCK_YELLOW),
                x=dx,
                y=dy,
                z=320,
            )
            parts.append(duck_body)

    return s3d.assembly("fest_duck_pond_water_trough", *parts)
