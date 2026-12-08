"""Standing galvanized steel beverage party tub packed with ice and drinks."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
BRUSHED = ("brushed_steel", "#9EA5AC")
ICE = ("snow", "#EAF6FA")
GREEN = ("glass", "#15803D")
RED = ("aluminium", "#DC2626")

TUB_W = 580
TUB_D = 380
TUB_H = 220
STAND_H = 520


def build():
    parts = []
    # 4-legged steel stand (z=0..520)
    for sx in (-240, 240):
        for sy in (-140, 140):
            leg = s3d.at(
                s3d.material(s3d.box(f"stand_leg_{sx}_{sy}", 32, 32, STAND_H), *STEEL),
                x=sx,
                y=sy,
                z=0,
            )
            parts.append(leg)

    # Cross braces connecting legs
    for sy in (-140, 140):
        brace = s3d.at(
            s3d.material(s3d.box(f"stand_brace_{sy}", 480, 20, 24), *STEEL),
            y=sy,
            z=240,
        )
        parts.append(brace)

    # Oval galvanized tub (z=520..740)
    with s3d.facets(8):
        tub_outer = s3d.extrude("galvanized_tub", s3d.ellipse(TUB_W, TUB_D), TUB_H)
        tub_inner = s3d.at(s3d.extrude("tub_cavity", s3d.ellipse(TUB_W - 24, TUB_D - 24), TUB_H - 16), z=16)
        tub = s3d.at(s3d.material(s3d.cut(tub_outer, tub_inner), *BRUSHED), z=STAND_H)
        parts.append(tub)

        # Snow ice bed inside tub
        ice_bed = s3d.at(
            s3d.material(s3d.extrude("tub_ice_bed", s3d.ellipse(TUB_W - 36, TUB_D - 36), 120), *ICE),
            z=STAND_H + 16,
        )
        parts.append(ice_bed)

        # 12 green and red beverage cans/bottles packed into ice
        for i in range(12):
            cx = -210 + (i % 6) * 84
            cy = -65 if i < 6 else 65
            mat = GREEN if i % 2 == 0 else RED
            can = s3d.at(
                s3d.material(s3d.cylinder(f"party_drink_{i}", 56, 110), *mat),
                x=cx,
                y=cy,
                z=STAND_H + 110,
            )
            parts.append(can)

    return s3d.assembly("party_cooler_tub_galvanized", *parts)
