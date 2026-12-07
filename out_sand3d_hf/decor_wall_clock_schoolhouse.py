"""Classic round retro schoolhouse wall clock."""
import math
import sand3d as s3d

BEZEL = ("painted_metal", "#2A343D")
FACE = ("ceramic", "#F4F1E8")
CHARCOAL = ("plastic", "#22252A")
CRIMSON = ("plastic", "#C9342C")
BRASS = ("brass", "#D8A84E")


def build():
    with s3d.facets(12):
        # Bezel spans y=-28..+28, z=0..340 (rx=90 centers Z at 0, so z=170 puts bottom at 0)
        bezel = s3d.at(
            s3d.material(s3d.tube("bezel_ring", 340, 296, 56), *BEZEL),
            y=28,
            z=170,
            rx=90,
        )

    with s3d.facets(10):
        # Recessed clock face spans y=-6..+10, z=20..320 (fits inside bezel without coplanar planes)
        face = s3d.at(
            s3d.material(s3d.cylinder("clock_face", 300, 16), *FACE),
            y=10,
            z=170,
            rx=90,
        )

    # 12 raised charcoal hour pips seated against face at y=-6 (span y=-16..-6)
    pips = []
    for i in range(12):
        rad = math.radians(i * 30)
        px = round(120 * math.sin(rad))
        pz = round(170 + 120 * math.cos(rad))
        pip = s3d.at(
            s3d.material(s3d.box(f"hour_pip_{i}", 10, 10, 14), *CHARCOAL),
            x=px,
            y=-11,
            z=pz - 7,
        )
        pips.append(pip)

    # Bold black hour and minute hands + crimson second hand anchored at clock center (x=0, z=170)
    hour_hand = s3d.at(
        s3d.material(s3d.box("hour_hand", 12, 10, 82), *CHARCOAL),
        x=0,
        y=-10,
        z=170,
        ry=-50,
    )
    minute_hand = s3d.at(
        s3d.material(s3d.box("minute_hand", 10, 10, 114), *CHARCOAL),
        x=0,
        y=-14,
        z=170,
        ry=30,
    )
    second_hand = s3d.at(
        s3d.material(s3d.box("second_hand", 10, 10, 118), *CRIMSON),
        x=0,
        y=-18,
        z=170,
        ry=160,
    )

    with s3d.facets(6):
        boss = s3d.at(
            s3d.material(s3d.cylinder("center_boss", 24, 18), *BRASS),
            y=-6,
            z=170,
            rx=90,
        )

    return s3d.assembly(
        "decor_wall_clock_schoolhouse",
        bezel,
        face,
        *pips,
        hour_hand,
        minute_hand,
        second_hand,
        boss,
    )
