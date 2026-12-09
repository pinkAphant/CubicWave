"""Forest Spirit Lantern Tree with four glowing spirit orbs."""
import sand3d as s3d

BARK = ("bark", "#5E422C")
LEAF = ("leaf", "#38823C")
GLOW = ("light", "#FFE878")

WIDTH = 1120
DEPTH = 1080
HEIGHT = 2240


def build():
    parts = []
    with s3d.facets(8):
        # Curving bonsai-like trunk rooted at z=0
        base = s3d.at(s3d.material(s3d.cylinder("tree_base", 320, 120), *BARK), z=0)
        seg1 = s3d.at(s3d.material(s3d.cylinder("trunk_seg_1", 220, 680), *BARK), x=0, y=0, z=120)
        seg2 = s3d.at(s3d.material(s3d.cylinder("trunk_seg_2", 170, 620), *BARK), x=120, y=40, z=760, ry=-14)
        seg3 = s3d.at(s3d.material(s3d.cylinder("trunk_seg_3", 130, 560), *BARK), x=260, y=60, z=1320, ry=-22)
        parts.extend([base, seg1, seg2, seg3])

        # Four leafy canopy boughs
        boughs = [
            (-340, -120, 1480, 460),
            (380, 180, 1640, 480),
            (-180, 280, 1820, 440),
            (120, -220, 1920, 460),
        ]
        for i, (bx, by, bz, bd) in enumerate(boughs):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"canopy_bough_{i}", bd), *LEAF), x=bx, y=by, z=bz))

        # Four glowing glass spirit orbs suspended beneath boughs
        orb_pos = [
            (-340, -120, 1280),
            (380, 180, 1420),
            (-180, 280, 1600),
            (120, -220, 1680),
        ]
        for i, (ox, oy, oz) in enumerate(orb_pos):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"spirit_orb_{i}", 140), *GLOW), x=ox, y=oy, z=oz))

    return s3d.assembly("druid_spirit_lantern_tree", *parts)
