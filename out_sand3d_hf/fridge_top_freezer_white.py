"""Classic 760mm white enamel top-freezer refrigerator 760x740x1780mm."""
import sand3d as s3d

W, D, H = 760, 740, 1780
T = 30
WHITE = ("painted_metal", "#F1F2F3")
CHROME = ("chrome", "#CFD6DD")
GLASS = ("glass", "#D8ECEF")
PLASTIC = ("plastic", "#E4EFF1")
STEEL = ("steel", "#9AA2AA")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _door(name, z0, h):
    parts = []
    y_door, st, w = -343, 40, 740
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(_b(f"{name}_stile_{tag}", st, 50, h, WHITE,
                        x=sx * (w / 2 - st / 2), y=y_door, z=z0))
    parts.append(_b(f"{name}_rail_bottom", w - 2 * st + 8, 50, st, WHITE,
                    y=y_door, z=z0 + 5))
    parts.append(_b(f"{name}_rail_top", w - 2 * st + 8, 50, st, WHITE,
                    y=y_door, z=z0 + h - st - 5))
    parts.append(_b(f"{name}_inset_panel", w - 2 * st - 20, 8, h - 2 * st - 10,
                    WHITE, y=-338, z=z0 + 50))
    # chrome bar pull, outer face flush with body front (y=-370)
    pc = z0 + h - 120
    parts.append(_b(f"{name}_handle_bar", 222, 18, 18, CHROME,
                    x=229, y=-357, z=pc - 9))
    parts.append(_b(f"{name}_handle_stand_l", 20, 12, 20, CHROME,
                    x=145, y=-348, z=pc - 10))
    parts.append(_b(f"{name}_handle_stand_r", 20, 12, 20, CHROME,
                    x=305, y=-348, z=pc - 10))
    return s3d.group(f"{name}_leaf", *parts)


def build():
    p = []
    p.append(_b("left_wall", T, D, H, WHITE, x=-(W / 2 - T / 2)))
    p.append(_b("right_wall", T, D, H, WHITE, x=(W / 2 - T / 2)))
    p.append(_b("back_panel", W - 2 * T - 8, T, H, WHITE, y=D / 2 - T / 2))
    p.append(_b("roof_panel", W - 2 * T - 8, 696, T, WHITE, y=-6, z=H - T))
    p.append(_b("floor_panel", W - 2 * T - 8, 696, 110, WHITE, y=-6))
    p.append(_b("mid_divider", W - 2 * T - 8, 696, 40, WHITE, y=-6, z=1250))
    p.append(_b("bottom_vent_grille", 640, 16, 70, STEEL, y=-362, z=20))
    for i, z in enumerate((400, 690, 980)):
        p.append(_b(f"glass_shelf_{i}", 660, 680, 10, GLASS, y=10, z=z))
    p.append(_b("freezer_wire_shelf", 660, 680, 8, STEEL, y=10, z=1560))
    p.append(_b("crisper_box", 660, 680, 260, PLASTIC, y=10, z=124))

    fz = _door("freezer_door", 1295, 475)
    fr = _door("fridge_door", 115, 1130)
    s3d.joint("freezer_door", fz, on=s3d.bbox(p[0], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 110))
    s3d.joint("fridge_door", fr, on=s3d.bbox(p[0], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 110))
    return s3d.assembly("fridge_top_freezer_white", *p, fz, fr)
