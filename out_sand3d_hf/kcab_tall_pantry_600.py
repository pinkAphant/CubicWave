"""Full-height 600mm tall kitchen pantry cupboard 600x600x2100mm."""
import sand3d as s3d

W, D, H = 600, 600, 2100
T = 16
BIRCH = ("birch", "#EAE4D8")
STEEL = ("brushed_steel", "#AEB5BC")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _door(name, z0, h):
    y_door, st, w = -280, 40, W - 8
    parts = []
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(_b(f"{name}_stile_{tag}", st, 24, h, BIRCH,
                        x=sx * (w / 2 - st / 2), y=y_door, z=z0))
    parts.append(_b(f"{name}_rail_bottom", w - 2 * st + 8, 24, st, BIRCH,
                    y=y_door, z=z0 + 5))
    parts.append(_b(f"{name}_rail_top", w - 2 * st + 8, 24, st, BIRCH,
                    y=y_door, z=z0 + h - st - 5))
    parts.append(_b(f"{name}_inset_panel", w - 2 * st - 20, 8, h - 2 * st - 10,
                    BIRCH, y=-274, z=z0 + 50))
    hx, pc = w / 2 - 44, z0 + 100
    parts.append(_b(f"{name}_pull_bar", 12, 12, 140, STEEL,
                    x=hx, y=-294, z=pc - 70))
    parts.append(_b(f"{name}_pull_stand_a", 8, 8, 22, STEEL,
                    x=hx, y=-284, z=pc - 71))
    parts.append(_b(f"{name}_pull_stand_b", 8, 8, 22, STEEL,
                    x=hx, y=-284, z=pc + 49))
    return s3d.group(f"{name}_leaf", *parts)


def build():
    p = []
    p.append(_b("back_panel", W - 2 * T - 8, T, H - 100, BIRCH, y=292, z=100))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"side_panel_{tag}", T, D - 2 * T, H - 148, BIRCH,
                    x=sx * (W / 2 - T / 2), z=124))
    p.append(_b("bottom_panel", W - 2 * T + 8, D - 2 * T, 24, BIRCH, z=100))
    p.append(_b("divider_mid", W - 2 * T + 8, D - 2 * T, 24, BIRCH, z=876))
    p.append(_b("top_panel", W - 2 * T + 8, D - 2 * T, 24, BIRCH,
                z=H - 24))
    p.append(_b("toe_kick", W - 120, D - 2 * T - 60, 100, BIRCH, y=30))
    # five fixed shelves, six clear pantry cavities
    for i, z in enumerate((120, 445, 770, 1095, 1420, 1745)):
        p.append(_b(f"pantry_shelf_{i}", W - 2 * T - 16, D - 2 * T + 8, 16,
                    BIRCH, z=z))

    du = _door("door_upper", 909, 1163)
    dl = _door("door_lower", 128, 739)
    s3d.joint("door_upper", du, on=s3d.bbox(p[1], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    s3d.joint("door_lower", dl, on=s3d.bbox(p[1], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    return s3d.assembly("kcab_tall_pantry_600", *p, du, dl)
