"""bar_counter_flip_gate - 900x780x1100 mm bartender pass-through lift-top bridge and saloon gate."""
import sand3d as s3d

W, D, H = 900, 780, 1100
WALNUT = ("walnut", "#5B3822")
LEATHER = ("leather", "#6E2226")
BRASS = ("brass", "#D4A446")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # twin walnut side jamb posts flanking a 720 mm clear walk-through gap
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"jamb_post_{tag}", 120, 160, 1100, WALNUT,
                    x=sx * (W / 2 - 60), z=0))
        p.append(_b(f"jamb_cap_{tag}", 112, 180, 40, BRASS,
                    x=sx * (W / 2 - 60), z=1056))
    p.append(_b("jamb_header", W - 16, 140, 52, WALNUT, z=1040))

    # hinged walnut half-gate panel (lower swing door)
    gate_parts = [
        _b("swing_gate_panel", 660, 34, 500, WALNUT, x=0, z=0),
        _b("swing_gate_leather_edge", 660, 16, 60, LEATHER, x=0, y=-24, z=430),
        _b("swing_gate_window", 280, 20, 200, ("glass", "#B8CCD4"),
           x=0, y=-8, z=150),
    ]
    gate = s3d.group("bar_swing_gate_leaf", *gate_parts)
    s3d.at(gate, x=0, y=0, z=120)
    s3d.joint("bar_swing_gate", gate, on=s3d.bbox(p[0], "+X-Z"),
              kind="revolute", axis="Z", range=(-95, 95))
    p.append(gate)

    # hinged lift-up countertop bridge leaf
    flap_parts = [
        _b("flap_leaf_top", 720, D, 50, WALNUT, x=0, z=0),
        _b("flap_leaf_leather_edge", 700, 20, 40, LEATHER, x=0, y=-(D / 2 - 16), z=16),
    ]
    flap = s3d.group("bar_flap_lift_leaf", *flap_parts)
    s3d.at(flap, y=0, z=1044, ry=0)
    s3d.joint("bar_flap_lift", flap, on=s3d.bbox(p[1], "+X+Z"),
              kind="revolute", axis="Y", range=(0, 95))
    p.append(flap)
    return s3d.assembly("bar_counter_flip_gate", *p)
