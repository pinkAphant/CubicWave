"""Tabletop mini Christmas tree in burlap pot with 12 mini ornaments and brass star."""
import math
import sand3d as s3d

BURLAP = ("fabric", "#B5976E")
RIBBON_RED = ("velvet", "#C9322C")
BARK = ("bark", "#5E3F27")
PINE = ("leaf", "#2A663F")
ORN_RED = ("glossy_plastic", "#D9322C")
ORN_GOLD = ("glossy_plastic", "#E3B543")
BRASS = ("brass", "#DFB24C")


def build():
    parts = []
    with s3d.facets(12):
        # Tapered burlap-wrapped pot at z=0
        pot = s3d.material(s3d.cone("burlap_pot", 110, 100, d2=144), *BURLAP)
        parts.append(s3d.at(pot, z=0))

        # Red ribbon collar around upper pot
        collar = s3d.material(s3d.cylinder("pot_ribbon_collar", 148, 20), *RIBBON_RED)
        parts.append(s3d.at(collar, z=76))

        # Short bark trunk
        trunk = s3d.material(s3d.cylinder("tree_trunk", 36, 56), *BARK)
        parts.append(s3d.at(trunk, z=100))

        # 3 stacked 10-gon deep-green pine cones (z = 140..470)
        tiers = [
            (280, 90, 160, 140),
            (210, 60, 140, 240),
            (140, 14, 140, 330),
        ]
        for idx, (d_bot, d_top, h, z0) in enumerate(tiers, 1):
            cone = s3d.material(s3d.cone(f"pine_tier_{idx}", d_bot, h, d2=d_top), *PINE)
            parts.append(s3d.at(cone, z=z0))

    # 12 bright red and gold mini ornaments studded on the 3 tiers
    ornament_specs = [
        (124, 170, 0), (124, 170, 72), (124, 170, 144), (124, 170, 216), (124, 170, 288),
        (92, 270, 36), (92, 270, 126), (92, 270, 216), (92, 270, 306),
        (56, 366, 15), (56, 366, 135), (56, 366, 255),
    ]
    with s3d.facets(6):
        for idx, (rad_mm, oz, ang) in enumerate(ornament_specs):
            rad = math.radians(ang)
            ox = int(round(rad_mm * math.cos(rad)))
            oy = int(round(rad_mm * math.sin(rad)))
            mat = ORN_RED if (idx % 2 == 0) else ORN_GOLD
            orn = s3d.material(s3d.sphere(f"ornament_{idx+1}", 22), *mat)
            parts.append(s3d.at(orn, x=ox, y=oy, z=oz))

    # Chunky brass star at top (z = 464..520) with connecting post
    with s3d.facets(8):
        star_post = s3d.material(s3d.cylinder("star_post", 18, 24), *BRASS)
        parts.append(s3d.at(star_post, z=462))
    star_pts = []
    for i in range(10):
        r = 28 if (i % 2 == 0) else 12
        a = math.radians(90 + i * 36)
        star_pts.append((int(round(r * math.cos(a))), int(round(r * math.sin(a)))))
    star = s3d.material(s3d.extrude("brass_star", s3d.poly(star_pts), 14), *BRASS)
    parts.append(s3d.at(star, y=7, z=492, rx=90))

    return s3d.assembly("hol_xmas_tree_tabletop", *parts)
