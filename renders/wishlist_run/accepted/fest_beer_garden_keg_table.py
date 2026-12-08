"""Rustic Oktoberfest wooden beer-garden tap counter with oak kegs, brass taps, and steins."""
import sand3d as s3d

OAK = ("oak", "#8B5A2B")
KEG_OAK = ("oak", "#7A4E2D")
BRASS = ("brass", "#D4A843")
GLASS = ("glass", "#E6F4F8")
FOAM = ("foam", "#F5F0DC")

WIDTH = 1800
DEPTH = 920
HEIGHT = 1120


def build():
    parts = []
    # 4 oak corner legs (100 x 100 x 860)
    for lx in (-820, 820):
        for ly in (-380, 380):
            parts.append(s3d.at(s3d.material(s3d.box(f"bar_leg_{lx}_{ly}", 100, 100, 860), *OAK), x=lx, y=ly, z=0))

    # Lower stretcher shelf
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1640, 720, 40), *OAK), z=220))

    # Thick oak bar counter top (z=860..920)
    parts.append(s3d.at(s3d.material(s3d.box("bar_counter_top", WIDTH, DEPTH, 60), *OAK), z=860))

    # 2 banded oak kegs flanking the counter
    with s3d.facets(8):
        for kx in (-620, 620):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"keg_body_{kx}", 360, 560), *KEG_OAK), x=kx, y=0, z=260))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"keg_band_1_{kx}", 376, 36), *BRASS), x=kx, y=0, z=380))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"keg_band_2_{kx}", 376, 36), *BRASS), x=kx, y=0, z=680))

    # Twin brass draft tap towers rising to z=1120
    for tx in (-180, 180):
        parts.append(s3d.at(s3d.material(s3d.box(f"tap_tower_{tx}", 80, 80, 200), *BRASS), x=tx, y=0, z=920))
        parts.append(s3d.at(s3d.material(s3d.box(f"tap_spout_{tx}", 30, 120, 30), *BRASS), x=tx, y=-60, z=960))

    # 4 glass steins with foam tops on counter
    with s3d.facets(8):
        for sx in (-420, -280, 280, 420):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stein_{sx}", 110, 160), *GLASS), x=sx, y=-220, z=920))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"foam_{sx}", 100, 30), *FOAM), x=sx, y=-220, z=1080))

    return s3d.assembly("fest_beer_garden_keg_table", *parts)
