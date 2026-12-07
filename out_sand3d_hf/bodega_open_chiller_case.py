"""Open-front refrigerated grab-and-go dairy and sandwich multideck chiller."""
import sand3d as s3d

DARK_GREY = ("painted_metal", "#32373E")
STEEL = ("brushed_steel", "#B8C0C8")
GLASS = ("glass", "#DDF0F4")
LIGHT = ("light", "#FFF8E8")
MILK_WHITE = ("glossy_plastic", "#F2F4F0")
SANDWICH_TAN = ("plastic", "#DFC28C")
SANDWICH_GRN = ("plastic", "#4CA65A")

WIDTH = 1800
DEPTH = 820
HEIGHT = 1980


def build():
    parts = []
    # Lower compressor base (z=0..380) + stainless bumper rail protruding 12 mm on -Y
    base = s3d.at(
        s3d.material(s3d.box("chiller_compressor_base", WIDTH, DEPTH - 12, 380), *DARK_GREY),
        y=6,
        z=0,
    )
    bumper = s3d.at(
        s3d.material(s3d.box("chiller_bumper_rail", WIDTH, 20, 44), *STEEL),
        y=-(DEPTH // 2 - 10),
        z=300,
    )
    # Rear insulated back wall (z=380..1980)
    back_wall = s3d.at(
        s3d.material(s3d.box("chiller_back_wall", WIDTH, 80, 1600), *DARK_GREY),
        y=DEPTH // 2 - 40,
        z=380,
    )
    # Overhanging canopy header (z=1780..1980) with warm-white light downstrip
    canopy = s3d.at(
        s3d.material(s3d.box("chiller_canopy_header", WIDTH, DEPTH - 80, 200), *DARK_GREY),
        y=-40,
        z=1780,
    )
    light_strip = s3d.at(
        s3d.material(s3d.box("chiller_canopy_light", WIDTH - 100, 40, 14), *LIGHT),
        y=-300,
        z=1770,
    )
    parts.extend([base, bumper, back_wall, canopy, light_strip])

    # Protective side glass cheek wings (z=380..1780)
    for side, sx in [("left", -(WIDTH // 2 - 16)), ("right", WIDTH // 2 - 16)]:
        wing = s3d.at(
            s3d.material(s3d.box(f"chiller_side_glass_{side}", 16, DEPTH - 120, 1400), *GLASS),
            x=sx,
            y=-20,
            z=380,
        )
        parts.append(wing)

    # 4 tiered brushed_steel shelves stocked with milk cartons and sandwich wedge packs
    shelf_zs = [420, 740, 1060, 1380]
    for s_idx, sz in enumerate(shelf_zs):
        shelf = s3d.at(
            s3d.material(s3d.box(f"chiller_shelf_{s_idx + 1}", WIDTH - 64, 520, 18), *STEEL),
            y=70,
            z=sz,
        )
        parts.append(shelf)

        for p_idx in range(8):
            px = -700 + p_idx * 200
            if s_idx % 2 == 0:
                item = s3d.at(
                    s3d.material(s3d.box(f"chiller_milk_{s_idx}_{p_idx}", 90, 90, 180), *MILK_WHITE),
                    x=px,
                    y=20,
                    z=sz + 16,
                )
            else:
                mat = SANDWICH_TAN if p_idx % 2 == 0 else SANDWICH_GRN
                item = s3d.at(
                    s3d.material(s3d.wedge(f"chiller_sandwich_{s_idx}_{p_idx}", 86, 120, 110), *mat),
                    x=px,
                    y=20,
                    z=sz + 16,
                )
            parts.append(item)

    return s3d.assembly("bodega_open_chiller_case", *parts)
