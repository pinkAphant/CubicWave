"""Stylized low-poly carousel chariot bench with brass cherub-wing reliefs."""
import sand3d as s3d

BLUE = ("painted_metal", "#285898")
BRASS = ("brass", "#D8AE42")
VELVET = ("velvet", "#A82028")
STEEL = ("brushed_steel", "#B8C2CC")


def build():
    parts = []
    # Twin scrolled carousel chassis runners at z=0
    for side, sx in [("left", -520), ("right", 520)]:
        runner = s3d.at(
            s3d.material(s3d.box(f"chassis_runner_{side}", 48, 1420, 48), *STEEL),
            x=sx,
            y=0,
            z=0,
        )
        parts.append(runner)

    # Central pedestal column
    pedestal = s3d.at(
        s3d.material(s3d.box("carousel_pedestal", 220, 220, 260), *BLUE),
        x=0,
        y=0,
        z=48,
    )
    parts.append(pedestal)

    # Plush velvet seat cushion + backrest
    seat = s3d.at(
        s3d.material(s3d.box("velvet_seat_cushion", 1180, 560, 140), *VELVET),
        x=0,
        y=0,
        z=308,
    )
    backrest = s3d.at(
        s3d.material(s3d.box("velvet_backrest", 1180, 120, 520), *VELVET),
        x=0,
        y=240,
        z=448,
    )
    parts.extend([seat, backrest])

    # Brass cherub-wing side reliefs
    for side, sx in [("left", -625), ("right", 625)]:
        wing = s3d.at(
            s3d.material(s3d.box(f"cherub_wing_{side}", 60, 420, 320), *BRASS),
            x=sx,
            y=60,
            z=420,
            rx=12,
        )
        parts.append(wing)

    # Twin front brass scroll horns
    for side, sx in [("left", -520), ("right", 520)]:
        horn = s3d.at(
            s3d.material(s3d.box(f"scroll_horn_{side}", 56, 220, 56), *BRASS),
            x=sx,
            y=-620,
            z=340,
            rx=-24,
        )
        parts.append(horn)

    return s3d.assembly("ev_carousel_ride_gilded_chariot_bench", *parts)
