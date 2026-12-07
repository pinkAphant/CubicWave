"""Separate luxury king-size draped duvet comforter with sage turn-down cuff."""
import sand3d as s3d

LINEN = ("fabric", "#D4C8B4")
SAGE = ("fabric", "#7D8E7E")

WIDTH = 2140
DEPTH = 1740
HEIGHT = 380


def build():
    parts = []
    # Plush top baffle layer (z=280..355) + baffle pads to z=380
    top_slab = s3d.at(
        s3d.material(s3d.box("duvet_king_top", WIDTH, DEPTH, 75), *LINEN),
        z=280,
    )
    parts.append(top_slab)

    for rx in (-540, 0, 540):
        baffle = s3d.at(
            s3d.material(s3d.box(f"duvet_king_baffle_{rx}", 420, DEPTH - 240, 25), *LINEN),
            x=rx,
            y=-100,
            z=355,
        )
        parts.append(baffle)

    # Overhanging side & foot skirts to z=0
    skirt_l = s3d.at(s3d.material(s3d.box("duvet_king_skirt_l", 44, DEPTH, 280), *LINEN), x=-(WIDTH // 2 - 22), z=0)
    skirt_r = s3d.at(s3d.material(s3d.box("duvet_king_skirt_r", 44, DEPTH, 280), *LINEN), x=WIDTH // 2 - 22, z=0)
    skirt_f = s3d.at(s3d.material(s3d.box("duvet_king_skirt_f", WIDTH - 88, 44, 280), *LINEN), y=-(DEPTH // 2 - 22), z=0)
    parts.extend([skirt_l, skirt_r, skirt_f])

    # Contrasting sage-green rolled turn-down cuff along +Y
    cuff = s3d.at(
        s3d.material(s3d.box("duvet_sage_cuff", WIDTH - 48, 260, 32), *SAGE),
        y=DEPTH // 2 - 150,
        z=348,
    )
    parts.append(cuff)

    return s3d.assembly("duvet_draped_king", *parts)
