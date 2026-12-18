"""Glowing Mana Crystal Spire 740x740x1480 mm seated at z=0."""
import sand3d as s3d

ROCK_MAT = ('rock', '#4C525A')
CRYSTAL_MAT = ('light', '#38D8FF')


def build():
    parts = []
    with s3d.facets(6):
        base = s3d.cone("spire_rock_base", 740, 320, 420)
        parts.append(s3d.material(base, *ROCK_MAT))
        for i in range(6):
            import math
            ang = i * math.pi / 3
            rx = int(round(220 * math.cos(ang)))
            ry = int(round(220 * math.sin(ang)))
            cr = s3d.at(s3d.cone(f"rock_tooth_{i}", 140, 260, 40), x=rx, y=ry, z=240)
            parts.append(s3d.material(cr, *ROCK_MAT))
        # Five tall hexagonal translucent cyan crystal pillars
        main = s3d.at(s3d.cone("mana_main_pillar", 220, 1160, 0), z=320)
        parts.append(s3d.material(main, *CRYSTAL_MAT))
        for i in range(4):
            import math
            ang = i * math.pi / 2
            px = int(round(150 * math.cos(ang)))
            py = int(round(150 * math.sin(ang)))
            ph = 720 + (i % 2) * 180
            pil = s3d.at(s3d.cone(f"mana_pillar_{i}", 130, ph, 0), x=px, y=py, z=280)
            parts.append(s3d.material(pil, *CRYSTAL_MAT))
    return s3d.assembly("crystal_node_mana_spire", *parts)
