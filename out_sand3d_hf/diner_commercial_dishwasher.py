"""diner_commercial_dishwasher - 740x760x1520 mm upright pass-through hood dishmachine."""
import sand3d as s3d

W, D, H = 740, 760, 1520
STEEL = ("brushed_steel", "#C2C8CE")
CHROME = ("chrome", "#DDE4EA")
BLUE = ("plastic", "#3478B8")
GREEN = ("plastic", "#2E8B45")
RED = ("plastic", "#B8302A")
BLACK = ("plastic", "#1E2024")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    with s3d.facets(10):
        # 4 tubular legs z=0..860 (span full X/Y extents)
        for sx, tx in ((-1, "l"), (1, "r")):
            for sy, ty in ((-1, "f"), (1, "b")):
                p.append(s3d.at(s3d.material(
                    s3d.cylinder(f"leg_{tx}{ty}", 70, 860), *CHROME),
                    x=sx * (W / 2 - 35), y=sy * (D / 2 - 35), z=0))
    # lower stretchers
    p.append(_b("stretcher_front", W - 140, 40, 40, STEEL, y=-(D / 2 - 55), z=420))
    p.append(_b("stretcher_back", W - 140, 40, 40, STEEL, y=(D / 2 - 55), z=420))

    # wash-tank base z=860..1360 with open-top cavity
    tank = _b("wash_tank_body", W - 40, D - 40, 500, STEEL, z=860)
    cavity = _b("tank_cavity_tool", W - 160, D - 160, 420, STEEL, z=980)
    tank = s3d.cut(tank, cavity)
    p.append(tank)
    # interior rack slide rails touching cavity walls + rack
    for sx in (-1, 1):
        p.append(_b(f"rack_rail_{sx}", 30, D - 220, 24, CHROME,
                    x=sx * (W / 2 - 95), z=1186))
    p.append(_b("dish_rack_frame", W - 220, D - 260, 40, BLUE, z=1210))
    for i in range(4):
        p.append(_b(f"dish_rack_peg_row_{i}", W - 240, 16, 90, BLUE,
                    y=-180 + i * 120, z=1250))

    # control panel on front face
    p.append(_b("control_panel", W - 120, 20, 90, ("painted_metal", "#2C3036"),
                y=-(D / 2 - 20), z=1290))
    with s3d.facets(8):
        p.append(s3d.at(s3d.material(s3d.cylinder("switch_green", 34, 24), *GREEN),
                        x=-120, y=-(D / 2 - 20), z=1335, rx=90))
        p.append(s3d.at(s3d.material(s3d.cylinder("switch_red", 34, 24), *RED),
                        x=-40, y=-(D / 2 - 20), z=1335, rx=90))
        p.append(s3d.at(s3d.material(s3d.cylinder("temp_gauge", 60, 24), *BLACK),
                        x=120, y=-(D / 2 - 20), z=1335, rx=90))

    # heavy 3-sided lifting wash hood on prismatic joint
    hood_parts = [
        _b("hood_top", W - 40, D - 40, 90, STEEL, z=1430),
        _b("hood_side_l", 50, D - 100, 170, STEEL, x=-(W / 2 - 65), z=1330),
        _b("hood_side_r", 50, D - 100, 170, STEEL, x=(W / 2 - 65), z=1330),
    ]
    handle = s3d.wire("hood_u_handle", [
        (-W / 2 + 120, -320, 1430), (-W / 2 + 120, -350, 1490),
        (W / 2 - 120, -350, 1490), (W / 2 - 120, -320, 1430)], 30)
    hood_parts.append(s3d.material(handle, *CHROME))
    hood = s3d.group("dish_hood_lift_leaf", *hood_parts)
    s3d.joint("dish_hood_lift", hood, on=s3d.bbox(tank, "+Y+Z"),
              kind="prismatic", axis="Z", range=(0, 420))
    p.append(hood)
    return s3d.assembly("diner_commercial_dishwasher", *p)
