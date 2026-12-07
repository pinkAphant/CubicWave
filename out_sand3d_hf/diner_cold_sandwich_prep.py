"""diner_cold_sandwich_prep - 1520x820x1140 mm refrigerated stainless sandwich/salad prep table."""
import sand3d as s3d

W, D, H = 1520, 820, 1140
STEEL = ("brushed_steel", "#C4CCD2")
BOARD = ("plastic", "#F2F2EC")
BLACK = ("painted_metal", "#2C3036")
LETTUCE = ("leaf", "#6FA84C")
TOMATO = ("plastic", "#C8422E")
CHEESE = ("foam", "#F0CE6A")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    with s3d.facets(10):
        for sx, tx in ((-1, "l"), (1, "r")):
            for sy, ty in ((-1, "f"), (1, "b")):
                p.append(s3d.at(s3d.material(
                    s3d.cylinder(f"caster_{tx}{ty}", 80, 60), *BLACK),
                    x=sx * (W / 2 - 90), y=(D / 2 - 30) if sy > 0 else -(D / 2 - 90), z=40, rx=90))
                p.append(_b(f"caster_fork_{tx}{ty}", 50, 90, 40, STEEL,
                            x=sx * (W / 2 - 90), y=sy * (D / 2 - 85), z=60))
    # insulated base cabinet z=80..840 (full-depth for Y=820), hollowed for two cold bays
    body = _b("insulated_base", W - 60, D, 760, STEEL, z=80)
    bay = _b("bay_cavity_tool", W - 140, D - 100, 640, STEEL, z=120)
    body = s3d.cut(body, bay)
    p.append(body)
    p.append(_b("base_top_frame", W - 40, D - 40, 56, STEEL, z=776))

    # twin hinged cold storage doors (front face)
    jamb = {"l": _b("door_jamb_l", 30, 30, 700, STEEL,
                   x=-(W / 2 - 65), y=-(D / 2 - 60), z=110),
            "r": _b("door_jamb_r", 30, 30, 700, STEEL,
                    x=(W / 2 - 65), y=-(D / 2 - 60), z=110)}
    p.extend(jamb.values())
    for sx, tag, axis in ((-1, "l", "-Z"), (1, "r", "Z")):
        cx = sx * (W / 4 - 20)
        dr = [
            _b(f"cold_door_{tag}_panel", W / 2 - 110, 26, 640, STEEL, x=cx, y=-(D / 2 - 40), z=120),
            _b(f"cold_door_{tag}_gasket", W / 2 - 160, 10, 560, BLACK, x=cx, y=-(D / 2 - 52), z=160),
            _b(f"cold_door_{tag}_handle", 24, 40, 320, STEEL,
               x=cx + sx * (W / 4 - 120), y=-(D / 2 - 62), z=300),
        ]
        leaf = s3d.group(f"cold_door_{tag}_leaf", *dr)
        s3d.joint(f"cold_door_{tag}", leaf,
                  on=s3d.bbox(jamb[tag], "-X-Z" if tag == "l" else "+X-Z"),
                  kind="revolute", axis=axis, range=(0, 105))
        p.append(leaf)

    # full-width white cutting board deck at front z=850..880
    p.append(_b("cutting_board", W, 300, 30, BOARD, y=-(D / 2 - 190), z=850))
    # rear recessed cold trough + 8 hollow condiment pans with fills
    trough = _b("cold_trough", W - 120, 380, 70, STEEL, y=120, z=830)
    trough_cav = _b("trough_cavity_tool", W - 160, 340, 50, STEEL, y=120, z=850)
    p.append(s3d.cut(trough, trough_cav))
    fillings = [LETTUCE, TOMATO, CHEESE, LETTUCE, TOMATO, CHEESE, LETTUCE, TOMATO]
    for i in range(8):
        x = -567 + (i % 4) * 378
        y = 30 + (i // 4) * 180
        p.append(_b(f"condiment_pan_{i}", 260, 150, 80, STEEL, x=x, y=y, z=850))
        p.append(_b(f"condiment_fill_{i}", 280, 170, 44, fillings[i], x=x, y=y, z=890))

    # angled insulated hood (sloped extruded lid) hinged along the back
    LID = [(-230, 990), (-230, 1030), (230, 1140), (230, 1100)]  # (y, z)
    lid = s3d.extrude("pan_lid_panel", s3d.poly([(-zz, yy) for yy, zz in LID]), W - 100)
    lid = s3d.at(lid, ry=90, x=-(W - 100) // 2)
    lip = _b("pan_lid_front_lip", W - 100, 30, 90, STEEL, y=-245, z=960)
    hood = s3d.group("pan_lid_hinge_leaf", s3d.material(lid, *STEEL), lip)
    s3d.joint("pan_lid_hinge", hood, on=s3d.bbox(body, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 95))
    p.append(hood)
    return s3d.assembly("diner_cold_sandwich_prep", *p)
