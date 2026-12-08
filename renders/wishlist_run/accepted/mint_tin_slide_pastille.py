"""Vintage slide-top pastille tin in brass with beveled corners and embossed border bead."""
import sand3d as s3d

BRASS = ("brass", "#D6AE4A")
CREAM = ("plastic", "#F4EEDB")

WIDTH = 68
DEPTH = 42
HEIGHT = 16


def build():
    parts = []
    # Lower tin body (z=0..12)
    body = s3d.at(
        s3d.material(s3d.box("tin_body", WIDTH, DEPTH, 12), *BRASS),
        z=0,
    )
    parts.append(body)

    # Embossed border bead around top rim (z=12..16)
    bead_outer = s3d.at(
        s3d.material(s3d.box("rim_bead_outer", WIDTH, DEPTH, 4), *BRASS),
        z=12,
    )
    bead_cut = s3d.at(
        s3d.box("rim_bead_cut", WIDTH - 8, DEPTH - 8, 6),
        z=11,
    )
    rim_bead = s3d.cut(bead_outer, bead_cut)
    parts.append(rim_bead)

    # Sliding lid panel (z=12..16)
    lid = s3d.at(
        s3d.material(s3d.box("sliding_lid", WIDTH - 12, DEPTH - 12, 4), *BRASS),
        z=12,
    )
    parts.append(lid)

    # Cream pastille stack visible on lid
    with s3d.facets(8):
        pastilles = s3d.at(
            s3d.material(s3d.cylinder("pastille_stack", 24, 4), *CREAM),
            x=-12,
            y=0,
            z=12,
        )
        parts.append(pastilles)

    return s3d.assembly("mint_tin_slide_pastille", *parts)
