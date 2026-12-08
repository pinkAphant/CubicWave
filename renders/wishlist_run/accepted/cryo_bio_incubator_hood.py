"""Laboratory biosafety laminar-flow incubator hood with angled glass sash and UV tube."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
CREAM = ("painted_metal", "#D4CFC4")
GLASS = ("glass", "#CDE4EA")
UV = ("light", "#AA66FF")

W, D, H = 1100, 740, 1480


def build():
    parts = []
    # Four-leg steel stand (z=0..860)
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"hood_leg_{sx}_{sy}", 48, 48, 860), *STEEL),
                x=sx * (W // 2 - 34),
                y=sy * (D // 2 - 34),
                z=0,
            )
            parts.append(leg)

    # Lower work deck (z=860..900)
    deck = s3d.at(
        s3d.material(s3d.box("hood_work_deck", W, D, 40), *CREAM),
        z=860,
    )
    parts.append(deck)

    # Rear wall (z=900..1480)
    rear_wall = s3d.at(
        s3d.material(s3d.box("hood_rear_wall", W, 40, 580), *CREAM),
        y=D // 2 - 20,
        z=900,
    )
    parts.append(rear_wall)

    # Side walls (z=900..1480)
    for sx in (-1, 1):
        side = s3d.at(
            s3d.material(s3d.box(f"hood_side_{sx}", 40, D - 40, 580), *CREAM),
            x=sx * (W // 2 - 20),
            y=-20,
            z=900,
        )
        parts.append(side)

    # Upper plenum canopy (z=1420..1480)
    plenum = s3d.at(
        s3d.material(s3d.box("hood_upper_plenum", W, D, 60), *CREAM),
        z=1420,
    )
    parts.append(plenum)

    # Angled glass sash window (z=900..1420)
    sash = s3d.at(
        s3d.material(s3d.box("hood_glass_sash", W - 80, 16, 520), *GLASS),
        y=-D // 2 + 120,
        z=900,
        rx=-10,
    )
    parts.append(sash)

    # Glowing UV sterilizer tube inside plenum (z=1400..1420)
    with s3d.facets(12):
        uv_tube = s3d.at(
            s3d.material(s3d.cylinder("hood_uv_tube", 24, W - 160), *UV),
            x=-(W - 160) // 2,
            y=0,
            z=1408,
            ry=90,
        )
        parts.append(uv_tube)

    return s3d.assembly("cryo_bio_incubator_hood", *parts)
