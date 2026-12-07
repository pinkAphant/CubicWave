"""Short 760mm bridge upper wall cabinet 760x350x420mm (base z=1350)."""
import sand3d as s3d

W, D, H = 760, 350, 420
T = 16
Z0 = 1350
BIRCH = ("birch", "#EAE4D8")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _door(name, x0):
    y_door, st, w, h = -151, 36, 364, H - 8
    z0 = Z0 + 4
    parts = []
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(_b(f"{name}_stile_{tag}", st, 24, h, BIRCH,
                        x=x0 + sx * (w / 2 - st / 2), y=y_door, z=z0))
    parts.append(_b(f"{name}_rail_bottom", w - 2 * st + 8, 24, st, BIRCH,
                    x=x0, y=y_door, z=z0 + 5))
    parts.append(_b(f"{name}_rail_top", w - 2 * st + 8, 24, st, BIRCH,
                    x=x0, y=y_door, z=z0 + h - st - 5))
    parts.append(_b(f"{name}_inset_panel", w - 2 * st - 20, 8, h - 2 * st - 10,
                    BIRCH, x=x0, y=-145, z=z0 + 50))
    return s3d.group(f"{name}_leaf", *parts)


def build():
    p = []
    p.append(_b("back_panel", W - 2 * T - 8, T, H - 16, BIRCH, y=D / 2 - T / 2,
                z=Z0 + 8))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"side_panel_{tag}", T, D - 8, H - 32, BIRCH,
                    x=sx * (W / 2 - T / 2), y=-4, z=Z0 + 16))
    p.append(_b("top_panel", W - 2 * T + 8, D - T, 16, BIRCH, z=Z0 + H - 16))
    p.append(_b("bottom_panel", W - 2 * T + 8, D - T, 16, BIRCH, z=Z0))

    dl = _door("door_l", -183)
    dr = _door("door_r", 183)
    s3d.joint("door_l", dl, on=s3d.bbox(p[1], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    s3d.joint("door_r", dr, on=s3d.bbox(p[2], "+X-Z"),
              kind="revolute", axis="Z", range=(0, 105))
    return s3d.assembly("kcab_upper_600_bridge_short", *p, dl, dr)
