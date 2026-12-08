"""3-tier wooden Día de los Muertos ofrenda altar with 9 candles."""
import sand3d as s3d

WIDTH = 1200
DEPTH = 680
HEIGHT = 1320

PINE = ("pine", "#c4965a")
PURPLE = ("fabric", "#6e2585")
CANDLE = ("light", "#ffaa33")
MARIGOLD = ("glossy_plastic", "#f5a623")
FRAME = ("walnut", "#5a3820")
PHOTO = ("ceramic", "#f0e6d2")

TIERS = [
    (1200, 680, 120),
    (920, 480, 360),
    (640, 300, 600),
]


def build():
    parts = []
    for i, (tw, td, th) in enumerate(TIERS):
        ty = i * 40
        parts.append(s3d.at(s3d.material(s3d.box(f"altar_tier_{i}", tw, td, th), *PINE), y=ty, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"purple_cloth_{i}", tw - 40, td - 40, 24), *PURPLE), y=ty, z=th))

    with s3d.facets(6):
        for i in range(9):
            tier = i // 3
            col = i % 3
            tx = (col - 1) * 220
            ty = tier * 40 - 120
            tz = TIERS[tier][2] + 24
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candle_{i}", 48, 140), *CANDLE), x=tx, y=ty, z=tz))

    parts.append(s3d.at(s3d.material(s3d.box("portrait_frame", 280, 32, 360), *FRAME), y=220, z=624))
    parts.append(s3d.at(s3d.material(s3d.box("portrait_photo", 220, 20, 280), *PHOTO), y=204, z=664))

    with s3d.facets(6):
        for i, (mx, my, mz) in enumerate([(-420, -180, 120), (420, -180, 120), (-280, 0, 360), (280, 0, 360), (-180, -80, 600), (180, -80, 600)]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"marigold_{i}", 90), *MARIGOLD), x=mx, y=my, z=mz))

    return s3d.assembly("wf_ddlm_ofrenda_3tier_wood", *parts)
