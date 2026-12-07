"""Wide 900mm double-door base cabinet with twin drawers 900x600x900mm."""
import sand3d as s3d

W, D, H = 900, 600, 900
T = 16
SAGE = ("birch", "#6B7D6E")
OAK = ("oak", "#A67948")
STEEL = ("brushed_steel", "#AEB5BC")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _drawer(name, x0):
    z0, h_face, pc = 656, 174, 743
    parts = []
    parts.append(_b(f"{name}_box", 370, 496, h_face - 32, SAGE,
                    x=x0, y=-24, z=z0 + 16))
    parts.append(_b(f"{name}_face", 430, 24, h_face, SAGE,
                    x=x0, y=-280, z=z0))
    parts.append(_b(f"{name}_pull_bar", 140, 12, 14, STEEL,
                    x=x0, y=-294, z=pc - 7))
    parts.append(_b(f"{name}_pull_stand_a", 10, 8, 24, STEEL,
                    x=x0 - 55, y=-290, z=pc - 12))
    parts.append(_b(f"{name}_pull_stand_b", 10, 8, 24, STEEL,
                    x=x0 + 55, y=-290, z=pc - 12))
    return s3d.group(f"{name}_leaf", *parts)


def _door(name, x0):
    y_door, st, w, z0, h = -280, 40, 442, 130, 524
    parts = []
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(_b(f"{name}_stile_{tag}", st, 24, h, SAGE,
                        x=x0 + sx * (w / 2 - st / 2), y=y_door, z=z0))
    parts.append(_b(f"{name}_rail_bottom", w - 2 * st + 8, 24, st, SAGE,
                    x=x0, y=y_door, z=z0 + 5))
    parts.append(_b(f"{name}_rail_top", w - 2 * st + 8, 24, st, SAGE,
                    x=x0, y=y_door, z=z0 + h - st - 5))
    parts.append(_b(f"{name}_inset_panel", w - 2 * st - 20, 8, h - 2 * st - 10,
                    SAGE, x=x0, y=-274, z=z0 + 50))
    parts.append(_b(f"{name}_pull_knob", 26, 16, 26, STEEL,
                    x=x0, y=-294, z=z0 + 250))
    return s3d.group(f"{name}_leaf", *parts)


def build():
    p = []
    p.append(_b("back_panel", W - 2 * T - 8, T, 760, SAGE, y=292, z=100))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"side_panel_{tag}", T, D - 2 * T, 736, SAGE,
                    x=sx * (W / 2 - T / 2), z=124))
    p.append(_b("bottom_panel", W - 2 * T + 8, D - 2 * T, 24, SAGE, z=100))
    p.append(_b("mid_deck", W - 2 * T + 8, D - 2 * T, 24, SAGE, z=666))
    p.append(_b("lower_mid_shelf", W - 2 * T - 16, D - 2 * T + 8, 16, SAGE,
                z=395))
    p.append(_b("toe_kick", W - 120, D - 2 * T - 60, 100, SAGE, y=30))
    counter = _b("countertop", W - 4, D - 20, 40, OAK, y=-10, z=860)
    s3d.chamfer(counter, 6, edges="all")
    p.append(counter)

    dl = _drawer("drawer_l", -221)
    dr = _drawer("drawer_r", 221)
    s3d.joint("drawer_l", dl, on=s3d.bbox(p[3], "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 380))
    s3d.joint("drawer_r", dr, on=s3d.bbox(p[3], "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 380))

    dleft = _door("door_l", -222)
    dright = _door("door_r", 222)
    s3d.joint("door_l", dleft, on=s3d.bbox(p[1], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    s3d.joint("door_r", dright, on=s3d.bbox(p[2], "+X-Z"),
              kind="revolute", axis="Z", range=(0, 105))
    return s3d.assembly("kcab_base_900_double", *p, dl, dr, dleft, dright)
