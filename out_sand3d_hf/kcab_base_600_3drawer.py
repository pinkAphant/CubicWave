"""Modular 600mm 3-drawer pot base cabinet 600x600x900mm."""
import sand3d as s3d

W, D, H = 600, 600, 900
T = 16
OAK = ("oak", "#A47647")
MARBLE = ("marble", "#EAE7E0")
STEEL = ("brushed_steel", "#AEB5BC")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _drawer(name, z0, h_face):
    pc = z0 + h_face // 2
    parts = []
    parts.append(_b(f"{name}_box", W - 68, 496, h_face - 32, OAK,
                    y=-24, z=z0 + 16))
    parts.append(_b(f"{name}_face", W - 8, 24, h_face, OAK,
                    y=-280, z=z0))
    parts.append(_b(f"{name}_pull_bar", 200, 12, 14, STEEL,
                    y=-294, z=pc - 7))
    parts.append(_b(f"{name}_pull_stand_a", 10, 8, 24, STEEL,
                    x=-70, y=-290, z=pc - 12))
    parts.append(_b(f"{name}_pull_stand_b", 10, 8, 24, STEEL,
                    x=70, y=-290, z=pc - 12))
    return s3d.group(f"{name}_leaf", *parts)


def build():
    p = []
    p.append(_b("back_panel", W - 2 * T - 8, T, 760, OAK, y=292, z=100))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"side_panel_{tag}", T, D - 2 * T, 736, OAK,
                    x=sx * (W / 2 - T / 2), z=124))
    p.append(_b("bottom_panel", W - 2 * T + 8, D - 2 * T, 24, OAK, z=100))
    p.append(_b("deck_1", W - 2 * T + 8, D - 2 * T, 24, OAK, z=316))
    p.append(_b("deck_2", W - 2 * T + 8, D - 2 * T, 24, OAK, z=586))
    p.append(_b("toe_kick", W - 120, D - 2 * T - 60, 100, OAK, y=30))
    counter = _b("countertop", W - 4, D - 20, 40, MARBLE, y=-10, z=860)
    s3d.chamfer(counter, 6, edges="all")
    p.append(counter)

    d1 = _drawer("drawer_1", 656, 174)
    d2 = _drawer("drawer_2", 330, 266)
    d3 = _drawer("drawer_3", 130, 192)
    for d, nm in ((d1, "drawer_1"), (d2, "drawer_2"), (d3, "drawer_3")):
        s3d.joint(nm, d, on=s3d.bbox(p[6], "-Y-Z"),
                  kind="prismatic", axis="-Y", range=(0, 400))
    return s3d.assembly("kcab_base_600_3drawer", *p, d1, d2, d3)
