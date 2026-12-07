"""C12 3000x3000x2550 mm elevated skatepark upper deck platform seated at z=0: solid concrete structural deck block z=0..1500 topped along the outer +Y edge by a three-rail tubular matte-blue guardrail (posts + three horizontal rails, z=1500..2550)."""
import sand3d as s3d

W, D, DECK_H = 3000, 3000, 1500
RAIL_H = 1050
CONC = ("concrete", "#ccc8bc")
BLUE = ("painted_metal", "#2f659c")


def build():
    deck = s3d.material(s3d.box("deck_block", W, D, DECK_H), *CONC)
    parts = [deck]
    rail_y = D / 2 - 60
    with s3d.facets(10):
        for i, px in enumerate((-1400, -700, 0, 700, 1400)):
            post = s3d.material(
                s3d.at(s3d.cylinder("rail_post_%d" % i, 40, RAIL_H), x=px, y=rail_y, z=DECK_H),
                *BLUE)
            parts.append(post)
        for j, zr in enumerate((DECK_H + 380, DECK_H + 700, DECK_H + 1010)):
            rail = s3d.material(
                s3d.at(s3d.cylinder("rail_bar_%d" % j, 36, W), ry=90, x=-W / 2, y=rail_y, z=zr),
                *BLUE)
            parts.append(rail)
    return s3d.assembly("c12_skate_deck_walkway_3x3", *parts)
