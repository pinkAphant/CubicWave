"""Upright walnut-sided reel-to-reel hi-fi tape deck with twin spoked reels and VU meters."""
import sand3d as s3d

WALNUT = ("walnut", "#72482C")
STEEL = ("brushed_steel", "#A2A8AE")
ALU = ("aluminium", "#CFD6DC")
VU_LIGHT = ("light", "#FFE499")
DARK = ("painted_metal", "#22252A")

WIDTH = 440
DEPTH = 240
HEIGHT = 480


def build():
    parts = []
    # Walnut side cheeks (440 x 240 x 480)
    for side, sx in [("left", -204), ("right", 204)]:
        cheek = s3d.at(
            s3d.material(s3d.box(f"walnut_cheek_{side}", 32, DEPTH, HEIGHT), *WALNUT),
            x=sx,
            z=0,
        )
        parts.append(cheek)

    # Walnut back panel & bottom shelf
    back = s3d.at(
        s3d.material(s3d.box("walnut_back_panel", 376, 24, HEIGHT - 24), *WALNUT),
        x=0,
        y=108,
        z=12,
    )
    bottom = s3d.at(
        s3d.material(s3d.box("walnut_bottom_shelf", 376, 216, 24), *WALNUT),
        x=0,
        y=-12,
        z=0,
    )
    parts.extend([back, bottom])

    # Brushed steel faceplate
    faceplate = s3d.at(
        s3d.material(s3d.box("brushed_steel_faceplate", 376, 24, 436), *STEEL),
        x=0,
        y=-96,
        z=24,
    )
    parts.append(faceplate)

    # Two 180 mm aluminium spoked tape reels (rx=90 centers Z at z=310, spans 216..404)
    with s3d.facets(18):
        for side, rx_pos in [("left", -96), ("right", 96)]:
            reel_rim = s3d.at(
                s3d.material(s3d.tube(f"tape_reel_rim_{side}", 180, 148, 28), *ALU),
                x=rx_pos,
                y=-108,
                z=310,
                rx=90,
            )
            reel_hub = s3d.at(
                s3d.material(s3d.cylinder(f"tape_reel_hub_{side}", 56, 36), *DARK),
                x=rx_pos,
                y=-108,
                z=310,
                rx=90,
            )
            parts.extend([reel_rim, reel_hub])

    # Twin glowing VU meters
    for side, mx in [("left", -96), ("right", 96)]:
        vu_bezel = s3d.at(
            s3d.material(s3d.box(f"vu_meter_bezel_{side}", 110, 16, 64), *DARK),
            x=mx,
            y=-112,
            z=120,
        )
        vu_glow = s3d.at(
            s3d.material(s3d.box(f"vu_meter_glow_{side}", 94, 12, 48), *VU_LIGHT),
            x=mx,
            y=-116,
            z=128,
        )
        parts.extend([vu_bezel, vu_glow])

    # Pinch roller bar & transport buttons
    roller_bar = s3d.at(
        s3d.material(s3d.box("pinch_roller_bar", 240, 20, 24), *DARK),
        x=0,
        y=-116,
        z=210,
    )
    parts.append(roller_bar)

    return s3d.assembly("retro_reel_to_reel_hifi", *parts)
