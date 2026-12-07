"""C12 3000x3000x3600 mm wrap-around porch outside-corner hip roof bay."""
import sand3d as s3d

PINE_DECK = ("pine", "#B88C5A")
ROCK_BASE = ("rock", "#7C7972")
BIRCH_COL = ("birch", "#F3F0E8")
ROOF_METAL = ("painted_metal", "#373E45")

W, D, H = 3000, 3000, 3600


def build():
    parts = []
    # 750 mm mitered pine corner deck at z=0..200 (L-shaped deck along -X and -Y)
    deck_a = s3d.at(s3d.material(s3d.box("porch_deck_x", 3000, 1500, 200), *PINE_DECK), x=0, y=-750, z=0)
    deck_b = s3d.at(s3d.material(s3d.box("porch_deck_y", 1500, 1500, 200), *PINE_DECK), x=-750, y=750, z=0)
    parts.extend([deck_a, deck_b])

    # Corner Craftsman column (rock base + white birch shaft) at (-1350, -1350)
    col_base = s3d.at(s3d.material(s3d.box("craftsman_rock_base", 300, 300, 820), *ROCK_BASE), x=-1350, y=-1350, z=200)
    col_shaft = s3d.at(s3d.material(s3d.box("craftsman_birch_shaft", 220, 220, 1580), *BIRCH_COL), x=-1350, y=-1350, z=1020)
    parts.extend([col_base, col_shaft])

    # L-shaped header beams at z=2600..2860
    beam_x = s3d.at(s3d.material(s3d.box("porch_header_x", 2960, 220, 260), *BIRCH_COL), x=20, y=-1350, z=2600)
    beam_y = s3d.at(s3d.material(s3d.box("porch_header_y", 220, 2740, 260), *BIRCH_COL), x=-1350, y=130, z=2600)
    parts.extend([beam_x, beam_y])

    # 3:12 charcoal painted_metal hipped corner roof (z=2860..3600) using pyramid loft
    r_bot = s3d.at(s3d.rect(3000, 3000), z=2860)
    r_top = s3d.at(s3d.rect(240, 240), z=3600)
    hip_roof = s3d.loft("hip_corner_roof", r_bot, r_top)
    hip_roof = s3d.at(s3d.material(hip_roof, *ROOF_METAL), x=0, y=0)
    parts.append(hip_roof)

    return s3d.assembly("c12_porch_roof_corner_hip_3x3", *parts)
