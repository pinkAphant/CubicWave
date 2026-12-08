"""Heart-shaped grapevine and crimson rose door wreath (440x100x440mm)."""
import math
import sand3d as s3d

OAK = ("oak", "#5C3A21")
ROSE = ("velvet", "#B82525")
RIBBON = ("velvet", "#FAF7F2")


def build():
    parts = []
    with s3d.facets(8):
        # Heart-contour oak vine frame (12-gon heart outline, 440x440mm)
        heart_pts = []
        for i in range(12):
            t = math.radians(i * 30)
            hx = 16 * (math.sin(t) ** 3) * 13.75
            hy = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
            heart_pts.append((round(hx), round(hy)))
        heart_vine = s3d.at(s3d.wire("heart_vine_frame", s3d.poly(heart_pts), 24, closed=True), z=220, rx=90)
        parts.append(s3d.material(heart_vine, *OAK))

        # Crimson rose clusters seated along the heart contour
        for i in range(0, 12, 2):
            t = math.radians(i * 30)
            hx = 16 * (math.sin(t) ** 3) * 13.75
            hy = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
            rose = s3d.at(s3d.sphere(f"rose_{i}", 48), x=round(hx), y=-18, z=round(220 + hy - 24))
            parts.append(s3d.material(rose, *ROSE))

        # Cream velvet ribbon bow at the bottom cleft
        bow_l = s3d.at(s3d.box("ribbon_bow_l", 48, 16, 32), x=-26, y=-24, z=14)
        bow_r = s3d.at(s3d.box("ribbon_bow_r", 48, 16, 32), x=26, y=-24, z=14)
        knot = s3d.at(s3d.box("ribbon_knot", 24, 20, 24), x=0, y=-26, z=10)
        parts.extend([s3d.material(bow_l, *RIBBON), s3d.material(bow_r, *RIBBON), s3d.material(knot, *RIBBON)])

    return s3d.assembly("val_wreath_red_rose_grapevine", *parts)
