"""Leather-bound spellbook propped open on a tilted oak desk stand."""
import sand3d as s3d

OAK_STAND = ("oak", "#5C3A21")
OAK_BOOK = ("oak", "#3F2718")
PARCHMENT = ("fabric", "#E5E0D5")
RUNE_GLOW = ("light", "#A855F7")
BRASS = ("brass", "#D4A446")


def build():
    parts = []
    # Miniature oak desk stand seated at z=0
    stand_base = s3d.at(s3d.material(s3d.box("lectern_base", 220, 180, 24), *OAK_STAND), z=0)
    stand_post = s3d.at(s3d.material(s3d.box("lectern_post", 64, 64, 96), *OAK_STAND), z=24)
    stand_top = s3d.at(s3d.material(s3d.box("lectern_top", 260, 200, 20), *OAK_STAND), z=120)
    parts.extend([stand_base, stand_post, stand_top])

    # Open spellbook resting on lectern_top (z=140..240)
    book_cover = s3d.at(s3d.material(s3d.box("spellbook_cover", 320, 240, 24), *OAK_BOOK), z=140)
    parts.append(book_cover)

    with s3d.facets(8):
        for side, sx in [("left", -76), ("right", 76)]:
            page_block = s3d.at(
                s3d.material(s3d.box(f"parchment_pages_{side}", 140, 210, 44), *PARCHMENT),
                x=sx,
                z=164,
            )
            parts.append(page_block)

        # Glowing rune sigil on the open book
        rune_ring = s3d.at(
            s3d.material(s3d.torus("rune_sigil_ring", 110, 14), *RUNE_GLOW),
            z=208,
        )
        rune_gem = s3d.at(
            s3d.material(s3d.sphere("rune_sigil_gem", 48), *RUNE_GLOW),
            z=208,
        )
        parts.extend([rune_ring, rune_gem])

    return s3d.assembly("hallow_spellbook_open_lectern", *parts)
