"""mon_art_brutalist_cantilever — 3200x2400x4600 mm brutalist cantilevered monolith.

Five trapezoidal concrete blocks stacked off-axis from a 2400x2400x360 base pad,
each overlapping the block below by 740 mm, with a copper-lined square pass-through
window cut through the central block.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#8f8d86")
CONCRETE_DK = ("concrete", "#6f6d67")
COPPER = ("copper", "#b0703a")
STEEL = ("brushed_steel", "#9ba3ab")

BLOCK_H = 1440
STEP = 700  # vertical rise per block -> 740 mm overlap


def _block(idx, x, y, rz):
    z0 = 360 + STEP * idx
    wb, db = 1900 - 40 * idx, 1500 - 40 * idx
    wt, dt = wb - 260, db - 220
    blk = s3d.loft(
        f"mono_block_{idx}",
        s3d.at(s3d.rect(wb, db), z=z0),
        s3d.at(s3d.rect(wt, dt), z=z0 + BLOCK_H),
    )
    return s3d.at(blk, x=x, y=y, rz=rz)


def build():
    pad = s3d.material(s3d.at(s3d.box("base_pad", 2400, 2400, 360), z=0), *CONCRETE_DK)

    blocks = [
        _block(0, 0, 0, 0),
        _block(1, 250, 100, 6),
        _block(2, 500, -40, -5),
        _block(3, 750, 50, 7),
        _block(4, 1130, 0, 0),
    ]

    # square pass-through window through central block (block 2: z=1760..3200, x center 500)
    win_cut = s3d.at(s3d.box("window_cut", 560, 2200, 560), x=500, y=0, z=2200)
    blocks[2] = s3d.cut(blocks[2], win_cut)
    # copper liner (1 mm interference fit) protruding past both faces of the block
    liner = s3d.box("copper_window_liner", 562, 1620, 562)
    liner = s3d.cut(liner, s3d.at(s3d.box("liner_bore", 482, 1800, 482), z=40))
    liner = s3d.at(liner, x=500, y=0, z=2199)

    parts = [pad, *[s3d.material(b, *CONCRETE) for b in blocks], s3d.material(liner, *COPPER)]

    # brushed-steel anchor shoe bolted on the pad's exposed corner
    shoe = s3d.at(s3d.box("pad_anchor_shoe", 220, 220, 60), x=-1000, y=-1000, z=350)
    parts.append(s3d.material(shoe, *STEEL))
    return s3d.assembly("mon_art_brutalist_cantilever", *parts)
