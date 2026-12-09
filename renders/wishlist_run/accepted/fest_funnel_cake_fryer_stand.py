"""Striped blue fairground funnel-cake and powdered-sugar kiosk with fryer vat."""
import sand3d as s3d

BLUE = ("painted_metal", "#2563EB")
WHITE = ("painted_metal", "#F8FAFC")
STEEL = ("brushed_steel", "#C2C8CE")
OAK = ("oak", "#D9A05B")
FABRIC = ("fabric", "#FAF7F2")
GOLD = ("painted_metal", "#E5A93B")

WIDTH = 1600
DEPTH = 1100
HEIGHT = 2200


def build():
    parts = []
    # Striped concession booth base (1520 x 1020 x 920 at z=0)
    for i in range(8):
        sx = -665 + i * 190
        mat = BLUE if i % 2 == 0 else WHITE
        parts.append(s3d.at(s3d.material(s3d.box(f"booth_stripe_{i}", 190, 1020, 920), *mat), x=sx, z=0))

    # Brushed steel counter top (z=920..960)
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", WIDTH, DEPTH, 40), *STEEL), z=920))

    # Fryer vat, batter pitcher, and oak funnel-cake plates on counter
    parts.append(s3d.at(s3d.material(s3d.box("fryer_vat", 420, 420, 180), *STEEL), x=-420, y=80, z=960))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("batter_pitcher", 200, 260), *STEEL), x=420, y=120, z=960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_plate_1", 240, 24), *FABRIC), x=80, y=-280, z=960))
        parts.append(s3d.at(s3d.material(s3d.cone("funnel_cake_1", 200, 60, d2=120), *OAK), x=80, y=-280, z=984))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_plate_2", 240, 24), *FABRIC), x=380, y=-280, z=960))
        parts.append(s3d.at(s3d.material(s3d.cone("funnel_cake_2", 200, 60, d2=120), *OAK), x=380, y=-280, z=984))

    # Four corner posts (z=960..2040)
    for px in (-740, 740):
        for py in (-490, 490):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{px}_{py}", 60, 60, 1080), *BLUE), x=px, y=py, z=960))

    # Striped canopy roof (z=2040..2200)
    for i in range(8):
        sx = -700 + i * 200
        mat = BLUE if i % 2 == 0 else WHITE
        parts.append(s3d.at(s3d.material(s3d.box(f"canopy_stripe_{i}", 200, DEPTH, 160), *mat), x=sx, z=2040))

    return s3d.assembly("fest_funnel_cake_fryer_stand", *parts)
