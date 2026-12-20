"""1920x4680x1340 mm 1970s fastback muscle coupe seated at z=0."""
import sand3d as s3d

PAINT = ("painted_metal", "#c83424")
CHROME = ("chrome", "#cfd6dc")
LIGHT = ("light", "#fff2c8")
GLASS = ("glass", "#d8eef4")
RUBBER = ("rubber", "#1e2024")
ALU = ("aluminium", "#c4ccd4")


def _door(side):
    sx = 1 if side == "r" else -1
    tag = side
    parts = []
    panel = s3d.material(s3d.box(f"door_panel_{tag}", 44, 1420, 620), *PAINT)
    parts.append(s3d.at(panel, x=sx * 922, y=120, z=340))
    win = s3d.material(s3d.box(f"door_window_{tag}", 30, 1240, 360), *GLASS)
    parts.append(s3d.at(win, x=sx * 900, y=120, z=960))
    handle = s3d.material(s3d.box(f"door_handle_{tag}", 24, 140, 34), *CHROME)
    parts.append(s3d.at(handle, x=sx * 946, y=380, z=820))
    return s3d.group(f"door_{tag}_group", *parts)


def build():
    parts = []
    # lower body with flared wheel arches
    body = s3d.material(s3d.box("lower_body", 1840, 4560, 560), *PAINT)
    body = s3d.cut(body, s3d.at(s3d.cylinder("arch_cut_fl", 720, 260), x=-960, y=-1420, z=340, ry=90))
    body = s3d.cut(body, s3d.at(s3d.cylinder("arch_cut_fr", 720, 260), x=960, y=-1420, z=340, ry=90))
    body = s3d.cut(body, s3d.at(s3d.cylinder("arch_cut_rl", 720, 260), x=-960, y=1380, z=340, ry=90))
    body = s3d.cut(body, s3d.at(s3d.cylinder("arch_cut_rr", 720, 260), x=960, y=1380, z=340, ry=90))
    parts.append(s3d.at(body, z=220))

    # sloped fastback roof
    roof = s3d.material(s3d.wedge("fastback_roof", 1620, 2200, 420, top=900), *PAINT)
    parts.append(s3d.at(roof, y=200, z=780))

    # twin chrome bumpers
    parts.append(s3d.at(s3d.material(s3d.box("bumper_front", 1920, 120, 150), *CHROME), y=-2280, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("bumper_rear", 1920, 120, 150), *CHROME), y=2280, z=300))

    # recessed quad headlights
    for sx in (-1, 1):
        for i in range(2):
            parts.append(s3d.at(s3d.material(s3d.box(f"headlight_{sx}_{i}", 220, 40, 120), *LIGHT),
                                x=sx * (320 + i * 240), y=-2290, z=560))

    # cabin glazing
    parts.append(s3d.at(s3d.material(s3d.box("windshield", 1500, 40, 420), *GLASS), y=-920, z=800, rx=-20))
    parts.append(s3d.at(s3d.material(s3d.box("rear_glass", 1500, 40, 380), *GLASS), y=1320, z=820, rx=20))

    # four tires on 5-spoke rims
    with s3d.facets(14):
        for sx in (-1, 1):
            for wy in (-1420, 1380):
                tag = f"{'l' if sx < 0 else 'r'}_{'f' if wy < 0 else 'r'}"
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{tag}", 680, 240), *RUBBER),
                                    x=sx * 840, y=wy, z=340, ry=90))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"rim_{tag}", 420, 260), *ALU),
                                    x=sx * 830, y=wy, z=340, ry=90))

    door_l = _door("l")
    door_r = _door("r")
    s3d.joint("door_l_hinge", door_l, on=s3d.bbox(body, "-X-Z"), kind="revolute", axis="Z", range=(0, 95))
    s3d.joint("door_r_hinge", door_r, on=s3d.bbox(body, "+X-Z"), kind="revolute", axis="Z", range=(0, 95))

    return s3d.assembly("roadtrip_muscle_fastback_coupe", *parts, door_l, door_r)
