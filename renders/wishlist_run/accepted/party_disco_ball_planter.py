"""Hanging mirror-tile disco ball pothos planter with trailing ivy."""
import sand3d as s3d

CHROME = ("chrome", "#DCE2E8")
MIRROR = ("chrome", "#E2E8F0")
LEAF = ("plastic", "#2E9E4B")
LEAF_LIGHT = ("plastic", "#52C46A")


def build():
    parts = []
    with s3d.facets(8):
        # 3-chain hanger seated at z=0
        for i, (cx, cy) in enumerate(((-60, -60), (60, -60), (0, 60))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chain_base_{i}", 24, 12), *CHROME), x=cx, y=cy, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chain_rod_{i}", 10, 220), *CHROME), x=cx, y=cy, z=12))

        # Open-top chrome mirror-tiled sphere planter (z=232..480)
        parts.append(s3d.at(s3d.material(s3d.sphere("disco_sphere", 220), *MIRROR), z=232))
        parts.append(s3d.at(s3d.material(s3d.cylinder("disco_rim", 140, 28), *CHROME), z=452))

        # Trailing ivy vines and leaves
        for i, (lx, ly, lz, s, mat) in enumerate((
            (-95, -20, 260, 48, LEAF),
            (95, 20, 270, 48, LEAF_LIGHT),
            (-70, 75, 250, 44, LEAF),
            (70, -75, 255, 44, LEAF_LIGHT),
            (0, -95, 245, 46, LEAF),
            (0, 95, 248, 46, LEAF_LIGHT),
        )):
            parts.append(s3d.at(s3d.material(s3d.box(f"ivy_leaf_{i}", s, s, s), *mat), x=lx, y=ly, z=lz, rz=i * 25))

    return s3d.assembly("party_disco_ball_planter", *parts)
