"""450mm single-door upper wall kitchen cabinet 450x350x760mm (base z=1350)."""
import sand3d as s3d

W, D, H = 450, 350, 760
T = 16
Z0 = 1350
BIRCH = ("birch", "#EAE4D8")
STEEL = ("brushed_steel", "#AEB5BC")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _door(name, w, pull_mat):
    y_door, st, h = -151, 40, H - 8
    z0 = Z0 + 4
    parts = []
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(_b(f"{name}_stile_{tag}", st, 24, h, BIRCH,
                        x=sx * (w / 2 - st / 2), y=y_door, z=z0))
    parts.append(_b(f"{name}_rail_bottom", w - 2 * st + 8, 24, st, BIRCH,
                    y=y_door, z=z0 + 5))
    parts.append(_b(f"{name}_rail_top", w - 2 * st + 8, 24, st, BIRCH,
                    y=y_door, z=z0 + h - st - 5))
    parts.append(_b(f"{name}_inset_panel", w - 2 * st - 20, 8, h - 2 * st - 10,
                    BIRCH, y=-145, z=z0 + 50))
    hx, pc = w / 2 - 44, z0 + h / 2
    parts.append(_b(f"{name}_pull_bar", 12, 12, 120, pull_mat,
                    x=hx, y=-169, z=pc - 60))
    parts.append(_b(f"{name}_pull_stand_a", 8, 8, 22, pull_mat,
                    x=hx, y=-159, z=pc - 71))
    parts.append(_b(f"{name}_pull_stand_b", 8, 8, 22, pull_mat,
                    x=hx, y=-159, z=pc + 49))
    return s3d.group(f"{name}_leaf", *parts)


def build():
    p = []
    p.append(_b("back_panel", W - 2 * T - 8, T, H - 16, BIRCH, y=D / 2 - T / 2,
                z=Z0 + 8))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"side_panel_{tag}", T, D - T, H - 32, BIRCH,
                    x=sx * (W / 2 - T / 2), z=Z0 + 16))
    p.append(_b("top_panel", W - 2 * T + 8, D - T, 16, BIRCH, z=Z0 + H - 16))
    p.append(_b("bottom_panel", W - 2 * T + 8, D - T, 16, BIRCH, z=Z0))
    for i, z in enumerate((20, 265)):
        p.append(_b(f"interior_shelf_{i}", W - 2 * T - 16, D - T - 12, 12,
                    BIRCH, z=Z0 + z))

    door = _door("door_main", W - 8, STEEL)
    s3d.joint("door_main", door, on=s3d.bbox(p[1], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    return s3d.assembly("kcab_upper_450_single", *p, door)
