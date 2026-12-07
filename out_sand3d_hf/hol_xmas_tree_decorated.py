"""Full 1.95 m festive Christmas tree with stand, ornaments, garlands, star."""
import math
import sand3d as s3d

RED_METAL = ("painted_metal", "#B82E29")
BARK = ("bark", "#5B3D26")
PINE = ("leaf", "#245938")
ORNAMENTS = [("glossy_plastic", "#C9342C"), ("glossy_plastic", "#E3B23C"),
             ("glossy_plastic", "#2C4EC9"), ("glossy_plastic", "#C8CDD4")]
LIGHT = ("light", "#FFE28A")
GOLD = ("light", "#FFD24A")


def build():
    parts = []
    with s3d.facets(8):
        tiers = [(1100, 400, 44), (920, 380, 360), (740, 360, 656),
                 (560, 340, 932), (380, 320, 1188)]
        # 4-leg floor stand
        for i in range(4):
            a = math.radians(i * 90)
            leg = s3d.cylinder(f"stand_leg_{i}", 36, 160)
            leg = s3d.at(leg, x=math.cos(a) * 40, y=math.sin(a) * 40, z=18,
                         rx=90, rz=90 + i * 90)
            parts.append(s3d.material(leg, *RED_METAL))
        hub = s3d.at(s3d.cylinder("stand_hub", 96, 44), z=34)
        parts.append(s3d.material(hub, *RED_METAL))
        trunk = s3d.at(s3d.cylinder("bark_trunk", 80, 1560), z=70)
        parts.append(s3d.material(trunk, *BARK))
        stem = s3d.at(s3d.cylinder("topper_stem", 24, 216), z=1600)
        parts.append(s3d.material(stem, *BARK))
    with s3d.facets(40):
        tiers = [(1100, 400, 44), (920, 380, 360), (740, 360, 656),
                 (560, 340, 932), (380, 320, 1188)]
        for i, (d, h, z0) in enumerate(tiers):
            bough = s3d.at(s3d.cone(f"bough_cone_{i}", d, h), z=z0)
            parts.append(s3d.material(bough, *PINE))
        apex = s3d.at(s3d.cone("apex_cone", 200, 130), z=1490)
        parts.append(s3d.material(apex, *PINE))
    with s3d.facets(6):
        for i, (d, h, z0) in enumerate(tiers):
            # glowing garland torus fused into the bough surface
            rs = 0.38 * d / 2.0
            garland = s3d.at(s3d.torus(f"garland_ring_{i}", int(rs * 2) - 8, 16),
                             z=z0 + int(h * 0.62))
            parts.append(s3d.material(garland, *LIGHT))
        # 24 ornaments: 6 on each of the 4 lower tiers, embedded in bough surface
        oi = 0
        for i, (d, h, z0) in enumerate(tiers[:4]):
            rs = 0.55 * d / 2.0 - 10
            for j in range(6):
                a = math.radians(j * 60 + i * 30)
                gx = math.cos(a) * rs
                gy = math.sin(a) * rs
                gz = z0 + int(h * 0.45)
                gem = s3d.at(s3d.cone(f"ornament_{oi}", 48, 26), x=gx, y=gy, z=gz, rx=180)
                parts.append(s3d.material(gem, *ORNAMENTS[oi % 4]))
                oi += 1
        # star topper
        star_pts = []
        for i in range(10):
            r = 82 if i % 2 == 0 else 36
            a = math.radians(90 + i * 36)
            star_pts.append((math.cos(a) * r, math.sin(a) * r))
        star = s3d.at(s3d.extrude("gold_star_topper", s3d.poly(star_pts), 140), z=1812)
        parts.append(s3d.material(star, *GOLD))
    return s3d.assembly("hol_xmas_tree_decorated", *parts)
