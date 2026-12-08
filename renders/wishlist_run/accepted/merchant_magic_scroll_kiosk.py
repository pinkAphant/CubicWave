"""Wizard Scroll & Tome Kiosk with pointed canopy and pigeonhole cubbies."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
VELVET = ("velvet", "#482878")
PAPER = ("fabric", "#E8DEC8")
BRASS = ("brass", "#D4A843")

WIDTH = 1560
DEPTH = 1080
HEIGHT = 2280


def build():
    parts = []
    # Walnut booth base & counter (z=0..920)
    parts.append(s3d.at(s3d.material(s3d.box("booth_base", WIDTH, DEPTH, 880), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", WIDTH + 40, DEPTH + 40, 40), *WALNUT), z=880))

    # Rear pigeonhole cubby wall (z=920..2040)
    cubby_wall = s3d.at(s3d.material(s3d.box("cubby_wall", WIDTH - 80, 120, 1120), *WALNUT), y=DEPTH // 2 - 80, z=920)
    parts.append(cubby_wall)

    # Stuffed paper scrolls in cubby slots
    with s3d.facets(8):
        for sx in (-520, -260, 0, 260, 520):
            for sz in (1080, 1380, 1680):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"scroll_{sx}_{sz}", 64, 220), *PAPER), x=sx, y=DEPTH // 2 - 140, z=sz, rx=90))

    # Pointed velvet canopy (z=2040..2280)
    parts.append(s3d.at(s3d.material(s3d.box("canopy_skirt", WIDTH + 60, DEPTH + 60, 120), *VELVET), z=2040))
    parts.append(s3d.at(s3d.material(s3d.wedge("canopy_peak", WIDTH + 60, DEPTH + 60, 120, top=0), *VELVET), z=2160))

    # Brass signboard on front counter
    parts.append(s3d.at(s3d.material(s3d.box("sign_board", 680, 36, 240), *BRASS), y=-DEPTH // 2 - 20, z=920))

    return s3d.assembly("merchant_magic_scroll_kiosk", *parts)
