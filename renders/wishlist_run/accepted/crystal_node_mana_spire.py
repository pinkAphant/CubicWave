"""Glowing Mana Crystal Spire 740x740x1480 mm seated at z=0."""
import sand3d as s3d

ROCK_MAT = ('rock', '#4C525A')
CRYSTAL_MAT = ('light', '#38D8FF')


def build():
    parts = []
    with s3d.facets(6):
        base = s3d.cone("spire_rock_base", 740, 260, 420)
        parts.append(s3d.material(base, *ROCK_MAT))
        # Five tall hexagonal translucent cyan crystal pillars
        heights = [1220, 1040, 920, 820, 720]
        offsets = [(0, 0), (-180, 60), (170, -80), (-90, -170), (110, 160)]
        for i, ((ox, oy), h) in enumerate(zip(offsets, heights)):
            d = 220 if i == 0 else 160
            pillar = s3d.at(s3d.cone(f"mana_pillar_{i}", d, h, d * 0.35), x=ox, y=oy, z=240)
            parts.append(s3d.material(pillar, *CRYSTAL_MAT))
    return s3d.assembly("crystal_node_mana_spire", *parts)
