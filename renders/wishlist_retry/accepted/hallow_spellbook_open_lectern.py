"""Leather-bound spellbook propped open on a tilted oak lectern with glowing rune."""
import sand3d as s3d

OAK_STAND = ("oak", "#5C3A21")
OAK_BOOK = ("oak", "#3F2718")
PARCHMENT = ("fabric", "#E5E0D5")
RUNE_GLOW = ("light", "#A855F7")
BRASS = ("brass", "#D4A446")

W, D, H = 320, 240, 160


def build():
    parts = []
    # Tilted oak mini desk stand seated at z=0
    stand_base = s3d.at(
        s3d.material(s3d.box("lectern_stand_base", 220, 180, 18), *OAK_STAND),
        z=0,
    )
    stand_post = s3d.at(
        s3d.material(s3d.box("lectern_stand_post", 64, 64, 56), *OAK_STAND),
        y=24,
        z=18,
    )
    stand_wedge = s3d.at(
        s3d.material(s3d.box("lectern_stand_wedge", 260, 200, 24), *OAK_STAND),
        z=56,
        rx=-14,
    )
    parts.extend([stand_base, stand_post, stand_wedge])

    # Open spellbook cover resting on wedge
    book_cover = s3d.at(
        s3d.material(s3d.box("spellbook_cover", 290, 210, 16), *OAK_BOOK),
        z=72,
        rx=-14,
    )
    parts.append(book_cover)

    # Fanned parchment pages (left & right)
    for side, sx in [("left", -72), ("right", 72)]:
        page_block = s3d.at(
            s3d.material(s3d.box(f"parchment_pages_{side}", 128, 186, 22), *PARCHMENT),
            x=sx,
            z=86,
            rx=-14,
        )
        parts.append(page_block)

    # Glowing purple rune sigil on right page
    with s3d.facets(8):
        rune_ring = s3d.at(
            s3d.material(s3d.torus("rune_sigil_ring", 64, 10), *RUNE_GLOW),
            x=72,
            y=-10,
            z=104,
            rx=-14,
        )
        rune_gem = s3d.at(
            s3d.material(s3d.sphere("rune_sigil_gem", 24), *RUNE_GLOW),
            x=72,
            y=-10,
            z=96,
            rx=-14,
        )
        parts.extend([rune_ring, rune_gem])

    # Brass eye clasp on front edge
    eye_clasp = s3d.at(
        s3d.material(s3d.box("eye_clasp", 28, 18, 28), *BRASS),
        y=-104,
        z=68,
        rx=-14,
    )
    parts.append(eye_clasp)

    return s3d.assembly("hallow_spellbook_open_lectern", *parts)
