"""Carved wooden THANKFUL mantel cutout plaque with brass leaf accents."""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
BIRCH = ("birch", "#D9A05B")
BRASS = ("brass", "#C99B45")

WIDTH = 340
DEPTH = 55
HEIGHT = 110


def build():
    parts = []
    # Chamfered oak plinth seated at z=0
    plinth = s3d.at(
        s3d.material(s3d.box("oak_plinth", WIDTH, DEPTH, 24), *OAK),
        z=0,
    )
    parts.append(plinth)

    # Bold block birch lettering for THANKFUL (spans x=-140..+140, z=24..110)
    letters = [
        ("T", -122, 36, 12, 86),
        ("H", -82, 36, 12, 86),
        ("A", -42, 36, 12, 86),
        ("N", -2, 36, 12, 86),
        ("K", 38, 36, 12, 86),
        ("F", 78, 36, 12, 86),
        ("U", 118, 36, 12, 86),
        ("L", 158, 36, 12, 86),
    ]
    for idx, (ch, lx, lw, ld, lh) in enumerate(letters):
        letter = s3d.at(
            s3d.material(s3d.box(f"birch_letter_{idx}_{ch}", lw, ld, lh), *BIRCH),
            x=lx,
            y=-8,
            z=24,
        )
        parts.append(letter)

    # Two brass leaf accents flanking the lettering
    with s3d.facets(8):
        for side, lx in [("left", -152), ("right", 152)]:
            leaf = s3d.at(
                s3d.material(s3d.cylinder(f"brass_leaf_{side}", 22, 14), *BRASS),
                x=lx,
                y=-20,
                z=42,
                rx=90,
            )
            parts.append(leaf)

    return s3d.assembly("thx_thankful_wooden_block_sign", *parts)
