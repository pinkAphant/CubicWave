"""Stylized low-poly ticket booth with upturned pagoda eaves and lantern (1500x1500x2850 mm)."""
import sand3d as s3d

RED = ("painted_metal", "#C82820")
OAK = ("oak", "#8C5C32")
LANTERN = ("light", "#FFD24C")
IRON = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("booth_floor", 1500, 1500, 120), *OAK))
    # Four oak corner posts
    for sx in (-660, 660):
        for sy in (-660, 660):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 110, 110, 1900), *OAK), x=sx, y=sy, z=120))
    # Counter band + lattice window grille on back
    parts.append(s3d.at(s3d.material(s3d.box("counter_band", 1320, 120, 420), *OAK), y=660, z=760))
    for gx in range(-540, 541, 180):
        parts.append(s3d.at(s3d.material(s3d.box(f"lattice_v_{gx}", 30, 30, 900), *OAK), x=gx, y=660, z=1180))
    for gz in (1250, 1550, 1850):
        parts.append(s3d.at(s3d.material(s3d.box(f"lattice_h_{gz}", 1200, 30, 30), *OAK), y=660, z=gz))
    # Flared pagoda roof: two stacked flared tiers
    parts.append(s3d.at(s3d.material(s3d.box("roof_tier1", 1500, 1500, 160), *RED), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("roof_tier2", 1100, 1100, 160), *RED), z=2180))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_crown", 700, 700, 510), *RED), z=2340))
    # Hanging paper lantern under the eaves
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("lantern", 220), *LANTERN), x=0, y=-620, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_cord", 20, 20, 160), *IRON), x=0, y=-620, z=1920))
    return s3d.assembly("ev_ticket_booth_pagoda_roof", *parts)
