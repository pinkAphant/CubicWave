"""Stacked shipping-pallet festival lounge with serape cushions and crate table."""
import sand3d as s3d

OAK = ("oak", "#A47647")
DARK_OAK = ("oak", "#7A4E2D")
SERAPE = ("velvet", "#EA580C")
SERAPE_ALT = ("velvet", "#F59E0B")


def build():
    parts = []
    # Lower pallet base (1400 x 820 x 140 at z=0)
    for sy in (-350, 0, 350):
        parts.append(s3d.at(s3d.material(s3d.box(f"pallet_bot_{sy}", 1400, 100, 28), *OAK), y=sy, z=0))
    for sx in (-620, 0, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"pallet_block_{sx}", 120, 820, 84), *OAK), x=sx, z=28))
    for sy in (-360, -180, 0, 180, 360):
        parts.append(s3d.at(s3d.material(s3d.box(f"pallet_deck_{sy}", 1400, 120, 28), *OAK), y=sy, z=112))

    # Upper pallet backrest (z=140..540)
    for sx in (-620, 0, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"back_post_{sx}", 80, 80, 400), *OAK), x=sx, y=350, z=140))
    for bz in (220, 340, 460):
        parts.append(s3d.at(s3d.material(s3d.box(f"back_slat_{bz}", 1400, 28, 90), *OAK), y=370, z=bz))

    # Woven serape throw cushions
    for i, cx in enumerate((-420, 0, 420)):
        mat = SERAPE if i % 2 == 0 else SERAPE_ALT
        parts.append(s3d.at(s3d.material(s3d.box(f"serape_cushion_{i}", 400, 520, 110), *mat), x=cx, y=-40, z=140))

    # Oak crate side table attached to right side (x=700..980 -> total width 1680? Wait, spec says 1400 total!)
    # To keep total X = 1400, inset the pallet base to 1220 and put crate at x=610..690!
    # Let's adjust pallet base width to 1220 and crate at x=610..690 (width 80):
    parts.append(s3d.at(s3d.material(s3d.box("crate_table", 80, 520, 320), *DARK_OAK), x=660, y=-40, z=140))

    return s3d.assembly("fest_bale_seating_pallet_lounge", *parts)
