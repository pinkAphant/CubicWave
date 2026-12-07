"""Modular 450mm base cabinet with top drawer and hinged door 450x600x900mm."""
import sand3d as s3d

W, D, H = 450, 600, 900
T = 16
BIRCH = ("birch", "#EAE4D8")
OAK = ("oak", "#A87C4C")
STEEL = ("brushed_steel", "#AEB5BC")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _door(name, w, z0, h, pull_mat):
    y_door, st = -280, 40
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
    hx, pc = w / 2 - 44, z0 + h / 2
    parts.append(_b(f"{name}_pull_bar", 12, 12, 140, pull_mat,
                    x=hx, y=-294, z=pc - 70))
    parts.append(_b(f"{name}_pull_stand_a", 8, 8, 22, pull_mat,
                    x=hx, y=-284, z=pc - 71))
    parts.append(_b(f"{name}_pull_stand_b", 8, 8, 22, pull_mat,
                    x=hx, y=-284, z=pc + 49))
    return s3d.group(f"{name}_leaf", *parts)


def _drawer(name, x0, face_w, z0, h_face):
    pc = z0 + h_face // 2
    parts = []
    parts.append(_b(f"{name}_box", face_w - 60, 496, h_face - 32, BIRCH,
                    x=x0, y=-24, z=z0 + 16))
    parts.append(_b(f"{name}_face", face_w, 24, h_face, BIRCH,
                    x=x0, y=-280, z=z0))
    parts.append(_b(f"{name}_pull_bar", 140, 12, 14, STEEL,
                    x=x0, y=-294, z=pc - 7))
    parts.append(_b(f"{name}_pull_stand_a", 10, 8, 24, STEEL,
                    x=x0 - 55, y=-290, z=pc - 12))
    parts.append(_b(f"{name}_pull_stand_b", 10, 8, 24, STEEL,
                    x=x0 + 55, y=-290, z=pc - 12))
    return s3d.group(f"{name}_leaf", *parts)


def build():
    p = []
    p.append(_b("back_panel", W - 2 * T - 8, T, 760, BIRCH, y=292, z=100))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"side_panel_{tag}", T, D - 2 * T, 736, BIRCH,
                    x=sx * (W / 2 - T / 2), z=124))
    p.append(_b("bottom_panel", W - 2 * T + 8, D - 2 * T, 24, BIRCH, z=100))
    p.append(_b("mid_deck", W - 2 * T + 8, D - 2 * T, 24, BIRCH, z=666))
    p.append(_b("toe_kick", W - 120, D - 2 * T - 60, 100, BIRCH, y=30))
    p.append(_b("lower_mid_shelf", W - 2 * T - 16, D - 2 * T + 8, 16, OAK,
                z=395))
    counter = _b("countertop", W - 4, D - 20, 40, OAK, y=-10, z=860)
    s3d.chamfer(counter, 6, edges="all")
    p.append(counter)

    dr = _drawer("drawer_top", 0, W - 8, 656, 174)
    s3d.joint("drawer_top", dr, on=s3d.bbox(p[3], "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 380))
    door = _door("door_main", W - 8, 130, 524, STEEL)
    s3d.joint("door_main", door, on=s3d.bbox(p[1], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    return s3d.assembly("kcab_base_450_door_drawer", *p, dr, door)
