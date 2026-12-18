"""Fairy Blossom Wand: 120x120x460 mm, birch spiral stem, leaf calyx, pastel lotus crystal tip."""
import sand3d as s3d

BIRCH = ("birch", "#DFD4C0")
LEAF = ("leaf", "#48A848")
GLOW = ("light", "#FF70C8")


def build():
    with s3d.facets(8):
        grip = s3d.at(s3d.material(s3d.cylinder("wand_grip", 22, 240), *BIRCH), z=0)
        stem = s3d.at(s3d.material(s3d.cone("spiral_stem", 20, 110, d2=12), *BIRCH), z=240)
        calyx = s3d.at(s3d.material(s3d.cone("leaf_calyx", 26, 46, d2=56), *LEAF), z=350)
        bud = s3d.at(s3d.material(s3d.cone("lotus_crystal", 56, 64, d2=0), *GLOW), z=396)
    return s3d.assembly("magic_wand_fairy_blossom", grip, stem, calyx, bud)
