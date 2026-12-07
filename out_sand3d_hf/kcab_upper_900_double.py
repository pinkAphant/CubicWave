"""900mm double-door upper wall kitchen cabinet 900x350x760mm, sage-green birch."""
import sand3d as s3d

W, D, H = 900, 350, 760
T = 16
SAGE = ("birch", "#6B7D6E")
BRASS = ("brass", "#CCA03D")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def door(name, x0, sgn):
    leaf = []
    y_door, st, w, h = -139, 40, 442, H - 8
    z0 = 4
    for sx, tag in ((-1, "l"), (1, "r")):
        leaf.append(_b(f"{name}_stile_{tag}", st, 24, h, SAGE,
                       x=x0 + sx * (w / 2 - st / 2), y=y_door, z=z0))
    for tag, z in (("top", z0 + h - st), ("bottom", z0 + st)):
        leaf.append(_b(f"{name}_rail_{tag}", w - 2 * st, 24, st, SAGE,
                       x=x0, y=y_door, z=z))
    leaf.append(_b(f"{name}_inset_panel", w - 2 * st - 20, 8, h - 2 * st - 20,
                   SAGE, x=x0, y=-135, z=z0 + st + 10))
    hx = x0 + sgn * 120
    leaf.append(_b(f"{name}_pull_bar", 14, 12, 130, BRASS, x=hx, y=-145, z=354))
    return s3d.group(f"{name}_leaf", *leaf)


def build():
    p = []
    p.append(_b("back_panel", W - 2 * T - 8, T, H - 32, SAGE, y=D / 2 - T, z=16))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"side_panel_{tag}", T, D, H, SAGE,
                    x=sx * (W / 2 - T / 2)))
    p.append(_b("top_panel", W - 2 * T + 8, D - T, 16, SAGE, z=H - 16))
    p.append(_b("bottom_panel", W - 2 * T + 8, D - T, 16, SAGE))
    # shelf TOPS at local z = 20 / 265 / 510 (12 mm shelves)
    for i, z in enumerate((8, 253, 498)):
        p.append(_b(f"interior_shelf_{i}", W - 2 * T - 16, D - T - 14, 12,
                    SAGE, z=z))
    dl = door("door_l", -222, 1)
    dr = door("door_r", 222, -1)
    s3d.joint("door_l", dl, on=s3d.bbox(p[1], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    s3d.joint("door_r", dr, on=s3d.bbox(p[2], "+X-Z"),
              kind="revolute", axis="Z", range=(0, 105))
    return s3d.assembly("kcab_upper_900_double", *p, dl, dr)
