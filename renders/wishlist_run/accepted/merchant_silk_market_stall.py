"""Silk & Spice Market Stall 2100x1280x2320 mm seated at z=0: pine four-post counter booth with striped sloped awning, spice bowls, and rolled cloth bolts."""
import sand3d as s3d

PINE = ("pine", "#9A7044")
RED = ("fabric", "#D83848")
CREAM = ("fabric", "#F4E8C8")
BRASS = ("brass", "#D8A84E")
TEAL = ("fabric", "#2E7D8C")


def build():
    parts = []
    # Four corner posts (2000 x 1080)
    for i, (px, py) in enumerate(((-1000, -540), (1000, -540), (-1000, 540), (1000, 540))):
        parts.append(s3d.at(s3d.material(s3d.box(f"stall_post_{i}", 80, 80, 2240), *PINE), x=px, y=py, z=0))

    # Front counter with recessed skirt
    counter = s3d.at(s3d.material(s3d.box("counter_body", 2000, 420, 880), *PINE), y=-430, z=0)
    parts.append(counter)
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 2100, 500, 60), *PINE), y=-430, z=880))

    # Striped sloped awning: 6 alternating red/cream slats over the back 3/4
    for i in range(6):
        sx = -875 + i * 350
        parts.append(s3d.at(s3d.material(s3d.box(f"awning_slat_{i}", 350, 1280, 40), *(RED if i % 2 == 0 else CREAM)), x=sx, y=0, z=2280, rx=-12))

    # Spice bowls on the counter
    with s3d.facets(8):
        for i, bx in enumerate((-600, -200, 200, 600)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spice_bowl_{i}", 220, 90), *BRASS), x=bx, y=-430, z=940))
            parts.append(s3d.at(s3d.material(s3d.dome(f"spice_mound_{i}", 180, 70), *(RED if i % 2 == 0 else TEAL)), x=bx, y=-430, z=1030))

    # Rolled cloth bolts standing in a crate at the right end
    crate = s3d.at(s3d.material(s3d.box("bolt_crate", 420, 420, 300), *PINE), x=760, y=200, z=0)
    parts.append(crate)
    with s3d.facets(8):
        for i, (bx, by, mat) in enumerate(((660, 120, RED), (860, 120, CREAM), (660, 300, TEAL), (860, 300, RED))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cloth_bolt_{i}", 140, 520), *mat), x=bx, y=by, z=300))

    return s3d.assembly("merchant_silk_market_stall", *parts)
