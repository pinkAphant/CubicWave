"""Charcoal street-corn elote grill cart with roasted cobs."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
EMBER = ("light", "#FF5A1A")
CORN = ("plastic", "#FFCA3A")
LIME = ("plastic", "#48C464")
CHILI = ("plastic", "#D42A2A")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-420, 420):
            for sy in (-200, 200):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 120, 44), *RUBBER), x=sx, y=sy, z=60, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("cart_frame", 960, 520, 40), *STEEL), z=120))
    for sx in (-420, 420):
        for sy in (-200, 200):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 560), *STEEL), x=sx, y=sy, z=160))
    trough = s3d.at(s3d.material(s3d.box("grill_trough", 920, 480, 180), *STEEL), z=720)
    cavity = s3d.at(s3d.box("grill_cavity", 860, 420, 140), z=780)
    parts.append(s3d.cut(trough, cavity))
    parts.append(s3d.at(s3d.material(s3d.box("charcoal_bed", 840, 400, 40), *EMBER), z=740))
    with s3d.facets(8):
        for i in range(6):
            cx = -340 + i * 136
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"corn_cob_{i}", 64, 240), *CORN), x=cx, y=-40, z=780, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("mayo_jar", 90, 90, 140), *LIME), x=320, y=140, z=740))
    parts.append(s3d.at(s3d.material(s3d.box("chili_jar", 90, 90, 140), *CHILI), x=420, y=140, z=740))
    return s3d.assembly("food_street_corn_elote_grill", *parts)
