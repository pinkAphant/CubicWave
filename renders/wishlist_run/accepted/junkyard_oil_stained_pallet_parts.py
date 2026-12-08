"""Wooden pallet loaded with scrap alternators, ring gears, and starter motor."""
import sand3d as s3d

PINE = ("pine", "#6E5842")
STEEL = ("steel", "#464A50")
DARK_STEEL = ("steel", "#2E3238")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    # 1220 x 1020 x 140 wooden pallet at z=0
    for i, sy in enumerate((-440, 0, 440)):
        parts.append(s3d.at(s3d.material(s3d.box(f"pallet_bot_{i}", 1220, 110, 22), *PINE), y=sy, z=0))
    for i in range(5):
        sx = -540 + i * 270
        parts.append(s3d.at(s3d.material(s3d.box(f"pallet_deck_{i}", 140, 1020, 22), *PINE), x=sx, z=118))

    # Scrap ring gears (hollowed with cut)
    with s3d.facets(10):
        for i, (gx, gy, gd) in enumerate(((-320, -220, 280), (280, 240, 240), (340, -260, 200))):
            ring = s3d.at(s3d.material(s3d.cylinder(f"ring_gear_{i}", gd, 64), *STEEL), x=gx, y=gy, z=140)
            hole = s3d.at(s3d.cylinder(f"ring_hole_{i}", gd - 90, 80), x=gx, y=gy, z=132)
            parts.append(s3d.cut(ring, hole))

        # Scrap alternator with copper winding bands
        alt_body = s3d.at(s3d.material(s3d.cylinder("alternator_body", 210, 240), *STEEL), x=-260, y=220, z=230, ry=90)
        parts.append(alt_body)
        for i, cx in enumerate((-320, -260, -200)):
            band = s3d.at(s3d.material(s3d.cylinder(f"alt_copper_{i}", 224, 24), *COPPER), x=cx, y=220, z=230, ry=90)
            parts.append(band)

        # Starter motor cylinder
        starter = s3d.at(s3d.material(s3d.cylinder("starter_motor", 140, 260), *DARK_STEEL), x=40, y=-40, z=210, ry=90)
        parts.append(starter)

    return s3d.assembly("junkyard_oil_stained_pallet_parts", *parts)
