"""3-shelf stainless restaurant bussing and dish cart with caster wheels and bus tubs."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
RUBBER = ("rubber", "#22252A")
TUB_GREY = ("plastic", "#646B73")
PLATE_WHITE = ("ceramic", "#F0EFE8")


def build():
    parts = []
    # 4 rubber caster wheels at z=0..80 (centered at z=40 so rx=90 sits at z=0..80, inside y=+-250)
    with s3d.facets(8):
        for sx in (-400, 400):
            for sy in (-214, 246):
                wheel = s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 80, 32), *RUBBER)
                parts.append(s3d.at(wheel, x=sx, y=sy, z=40, rx=90))

    # 4 tubular corner posts (x=+-428, y=+-238 -> 880 x 500 mm, z=68..916)
    for sx in (-428, 428):
        for sy in (-238, 238):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 24, 24, 848), *STEEL), x=sx, y=sy, z=68))

    # Top end-handle bars at z=916..940
    parts.append(s3d.at(s3d.material(s3d.box("handle_left", 24, 500, 24), *STEEL), x=-428, z=916))
    parts.append(s3d.at(s3d.material(s3d.box("handle_right", 24, 500, 24), *STEEL), x=428, z=916))

    # 3 lipped stainless shelves at z=200, z=520, z=840 (overlapping posts)
    for idx, sz in enumerate((200, 520, 840), 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_deck_{idx}", 856, 476, 20), *STEEL), z=sz))
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_lip_f_{idx}", 832, 12, 28), *STEEL), y=-220, z=sz + 20))
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_lip_b_{idx}", 832, 12, 28), *STEEL), y=220, z=sz + 20))

    # Two chunky grey hollowed bus tubs on z=216 and z=536 with stacked white ceramic plates
    for idx, (tx, tz) in enumerate(((-190, 216), (190, 536)), 1):
        tub_outer = s3d.at(s3d.material(s3d.box(f"bus_tub_{idx}", 360, 380, 140), *TUB_GREY), x=tx, z=tz)
        tub_cut = s3d.at(s3d.box(f"tub_cut_{idx}", 320, 340, 124), x=tx, z=tz + 20)
        parts.append(s3d.cut(tub_outer, tub_cut))
        with s3d.facets(8):
            plates = s3d.material(s3d.cylinder(f"plate_stack_{idx}", 210, 76), *PLATE_WHITE)
            parts.append(s3d.at(plates, x=tx, z=tz + 20))

    return s3d.assembly("diner_buss_cart_rolling", *parts)
