"""Inverted ceiling-mounted chandelier Christmas tree with hanging ornaments."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
PINE = ("plastic", "#1B5E20")
GOLD = ("glass", "#D4AF37")
LIGHT = ("light", "#FFE45E")

WIDTH = 920
DEPTH = 920
HEIGHT = 1650


def build():
    parts = []
    with s3d.facets(8):
        flange = s3d.at(s3d.material(s3d.cylinder("ceiling_flange", 220, 24), *STEEL), z=1626)
        stem = s3d.at(s3d.material(s3d.cylinder("ceiling_stem", 48, 120), *STEEL), z=1510)
        parts.extend([flange, stem])

        # 5 downward-tapering pine cone tiers (z=0 .. 1510)
        tiers = [
            (0, 920, 320),
            (220, 740, 280),
            (420, 560, 240),
            (600, 380, 200),
            (740, 220, 180),
        ]
        for i, (tz, td, th) in enumerate(tiers):
            cone = s3d.at(s3d.material(s3d.cone(f"pine_tier_{i}", td, th, d2=max(40, td // 3)), *PINE), z=tz)
            parts.append(cone)

        # Hanging gold teardrop ornaments
        for i, (ox, oy, oz) in enumerate([
            (-280, -120, 260), (260, -140, 320), (0, 260, 380),
            (-180, 180, 620), (190, 160, 660), (0, -200, 680),
        ]):
            orn = s3d.at(s3d.material(s3d.sphere(f"ornament_{i}", 64), *GOLD), x=ox, y=oy, z=oz)
            parts.append(orn)

        # Fairy-light rings
        for i, (lz, ld) in enumerate([(280, 780), (520, 520), (760, 280)]):
            ring = s3d.at(s3d.material(s3d.torus(f"fairy_ring_{i}", ld, 18), *LIGHT), z=lz)
            parts.append(ring)

    return s3d.assembly("xmas_tree_upside_down_ceiling", *parts)
