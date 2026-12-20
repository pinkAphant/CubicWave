"""Upright walnut-sided reel-to-reel hi-fi tape deck."""
import sand3d as s3d

WALNUT = ("walnut", "#72482C")
STEEL = ("brushed_steel", "#A2A8AE")
ALU = ("aluminium", "#CFD6DC")
VU_LIGHT = ("light", "#FFE499")
DARK = ("plastic", "#222428")

WIDTH = 440
DEPTH = 240
HEIGHT = 480


def build():
    parts = []
    # Walnut side cheeks (440 x 240 x 480)
    for side, sx in [("left", -206), ("right", 206)]:
        cheek = s3d.at(
            s3d.material(s3d.box(f"walnut_cheek_{side}", 28, DEPTH, HEIGHT), *WALNUT),
            x=sx,
            z=0,
        )
        parts.append(cheek)

    # Walnut back panel
    back = s3d.at(
        s3d.material(s3d.box("walnut_back", 384, 24, HEIGHT), *WALNUT),
        y=108,
        z=0,
    )
    parts.append(back)

    # Brushed steel faceplate (z=12..468)
    faceplate = s3d.at(
        s3d.material(s3d.box("steel_faceplate", 384, 24, 456), *STEEL),
        y=-108,
        z=12,
    )
    parts.append(faceplate)

    # Two 180 mm spoked tape reels (d=180 -> r=90, centers at z=320)
    with s3d.facets(18):
        for side, rx in [("left", -96), ("right", 96)]:
            reel = s3d.at(
                s3d.material(s3d.cylinder(f"tape_reel_{side}", 180, 24), *ALU),
                x=rx,
                y=-120,
                z=320,
                rx=90,
            )
            hub = s3d.at(
                s3d.material(s3d.cylinder(f"reel_hub_{side}", 56, 32), *DARK),
                x=rx,
                y=-124,
                z=320,
                rx=90,
            )
            parts.extend([reel, hub])

        # Twin VU meters
        for side, mx in [("left", -96), ("right", 96)]:
            vu = s3d.at(
                s3d.material(s3d.box(f"vu_meter_{side}", 120, 12, 64), *VU_LIGHT),
                x=mx,
                y=-122,
                z=140,
            )
            parts.append(vu)

    # Pinch rollers & transport buttons
    for i, bx in enumerate([-120, -40, 40, 120]):
        btn = s3d.at(
            s3d.material(s3d.box(f"transport_btn_{i}", 36, 16, 24), *DARK),
            x=bx,
            y=-124,
            z=60,
        )
        parts.append(btn)

    return s3d.assembly("retro_reel_to_reel_hifi", *parts)
