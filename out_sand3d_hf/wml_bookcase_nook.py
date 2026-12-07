"""Whimsical watermelon-themed kids bookcase with stepped rind-green frame, crimson backplate, oak feet, and colorful upright books."""
import sand3d as s3d

OAK = ("oak", "#9A6B3F")
RIND_DARK = ("painted_metal", "#1F5E2E")
RIND_LIGHT = ("painted_metal", "#7BC45A")
FLESH_RED = ("painted_metal", "#E83B4E")
CREAM = ("birch", "#EEF5DF")
BOOK_A = ("fabric", "#3B7AD9")
BOOK_B = ("fabric", "#F2A93B")


def build():
    parts = []
    for i, fx in enumerate([-360, 360]):
        parts.append(s3d.at(s3d.material(s3d.box(f"bookcase_foot_{i}", 80, 280, 80), *OAK), x=fx, y=0, z=0))

    outer = s3d.at(s3d.material(s3d.box("bookcase_outer_shell", 920, 320, 1020), *RIND_DARK), z=80)
    cubby_cut = s3d.at(s3d.box("bookcase_cubby_cavity", 840, 260, 940), y=-30, z=120)
    shell = s3d.cut(outer, cubby_cut)
    parts.append(shell)

    back_inset = s3d.at(s3d.material(s3d.box("crimson_back_lining", 832, 20, 932), *FLESH_RED), y=100, z=124)
    parts.append(back_inset)

    for i, sz in enumerate([410, 720]):
        parts.append(s3d.at(s3d.material(s3d.box(f"bookcase_shelf_{i}", 840, 240, 32), *CREAM), y=-20, z=sz))

    for i, bx in enumerate([-320, -270, -220, 120, 170]):
        mat = BOOK_A if i % 2 == 0 else BOOK_B
        parts.append(s3d.at(s3d.material(s3d.box(f"book_lower_{i}", 38, 180, 210), *mat), x=bx, y=-20, z=120))

    for i, bx in enumerate([-260, -210, 80, 130, 180]):
        mat = RIND_LIGHT if i % 2 == 0 else FLESH_RED
        parts.append(s3d.at(s3d.material(s3d.box(f"book_mid_{i}", 38, 180, 200), *mat), x=bx, y=-20, z=442))

    top_crest = s3d.at(s3d.material(s3d.box("top_rind_crest", 680, 240, 56), *RIND_LIGHT), z=1100)
    parts.append(top_crest)

    return s3d.assembly("wml_bookcase_nook", *parts)
