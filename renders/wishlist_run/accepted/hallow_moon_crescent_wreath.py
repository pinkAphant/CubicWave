"""Crescent moon black-twig and purple-rose wreath with brass star charm."""
import math
import sand3d as s3d

OAK = ("oak", "#27272A")
VELVET = ("velvet", "#7C3AED")
BRASS = ("brass", "#D4A843")

W, D, H = 380, 75, 440


def build():
    parts = []
    # Swept C-shaped black-twig vine frame (380 x 75 x 440)
    with s3d.facets(8):
        pts = []
        for i in range(9):
            ang = math.radians(45 + i * 31)
            x = round(170 * math.cos(ang))
            z = round(220 + 220 * math.sin(ang))
            pts.append((x, 0, z))
        vine = s3d.wire("crescent_vine_frame", pts, 22)
        parts.append(s3d.material(vine, *OAK))

        # Velvet roses along the crescent arc
        for i in range(1, 8):
            ang = math.radians(45 + i * 31)
            x = round(170 * math.cos(ang))
            z = round(220 + 220 * math.sin(ang))
            rose = s3d.at(s3d.sphere(f"velvet_rose_{i}", 46), x=x, y=-18, z=z - 23)
            parts.append(s3d.material(rose, *VELVET))

        # Dangling brass star charm at the bottom center
        charm_str = s3d.at(s3d.box("star_charm_cord", 10, 10, 60), x=0, y=0, z=0)
        parts.append(s3d.material(charm_str, *OAK))
        star = s3d.at(s3d.extrude("brass_star_charm", s3d.polygon(5, 56), 14), x=0, y=7, z=28, rx=90)
        parts.append(s3d.material(star, *BRASS))

    return s3d.assembly("hallow_moon_crescent_wreath", *parts)
