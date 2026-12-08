"""Four-burner stainless gas grill with twin side shelves and hinged hood."""
import sand3d as s3d

WIDTH = 1480
DEPTH = 640
HEIGHT = 1180
STEEL = ("steel", "#282C32")
CHROME = ("chrome", "#C8D0D8")
BRASS = ("brass", "#D8A84E")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    parts = []
    for sx, tag in ((-1, "l"), (1, "r")):
        for sy, end in ((-1, "front"), (1, "back")):
            parts.append(_b(f"grill_leg_{tag}_{end}", 48, 48, 720, STEEL,
                            x=sx * 620, y=sy * 240, z=0))
    parts.append(_b("lower_warming_rack", 1200, 440, 24, STEEL, z=220))
    parts.append(_b("base_cabinet_floor", 1280, 520, 32, CHROME, z=720))
    parts.append(_b("base_cabinet_back", 1280, 32, 120, CHROME, y=244, z=752))
    parts.append(_b("base_cabinet_side_l", 32, 520, 120, CHROME, x=-624, z=752))
    parts.append(_b("base_cabinet_side_r", 32, 520, 120, CHROME, x=624, z=752))
    parts.append(_b("base_cabinet_front_l", 600, 24, 120, CHROME, x=-310, y=-248, z=752))
    parts.append(_b("base_cabinet_front_r", 600, 24, 120, CHROME, x=310, y=-248, z=752))
    parts.append(_b("side_shelf_left", 100, 520, 24, CHROME, x=-690, z=840))
    parts.append(_b("side_shelf_right", 100, 520, 24, CHROME, x=690, z=840))
    parts.append(_b("cookbox_front", 1280, 32, 120, CHROME, y=-244, z=872))
    parts.append(_b("cookbox_back", 1280, 32, 120, CHROME, y=244, z=872))
    parts.append(_b("cookbox_side_l", 32, 520, 120, CHROME, x=-624, z=872))
    parts.append(_b("cookbox_side_r", 32, 520, 120, CHROME, x=624, z=872))
    parts.append(_b("grate_front", 1200, 24, 20, STEEL, y=-200, z=972))
    parts.append(_b("grate_back", 1200, 24, 20, STEEL, y=200, z=972))
    parts.append(_b("grate_side_l", 24, 400, 20, STEEL, x=-588, z=972))
    parts.append(_b("grate_side_r", 24, 400, 20, STEEL, x=588, z=972))
    for i in range(11):
        parts.append(_b(f"grate_bar_{i}", 16, 400, 20, STEEL,
                        x=-500 + i * 100, z=972))
    for i in range(4):
        parts.append(_b(f"control_knob_{i}", 48, 24, 48, BRASS,
                        x=-300 + i * 200, y=-268, z=800))

    door_l = _b("cabinet_door_left", 600, 24, 120, CHROME, x=-310, y=-260, z=752)
    door_r = _b("cabinet_door_right", 600, 24, 120, CHROME, x=310, y=-260, z=752)
    s3d.joint("cabinet_l_hinge", door_l, on=s3d.bbox(parts[10], "-X-Z"),
              kind="revolute", axis="Z", range=(0, 100))
    s3d.joint("cabinet_r_hinge", door_r, on=s3d.bbox(parts[11], "+X-Z"),
              kind="revolute", axis="Z", range=(0, 100))

    hood = _b("grill_hood", 1280, 520, 120, CHROME, z=992)
    s3d.joint("hood_hinge", hood, on=s3d.bbox(parts[19], "+Y+Z"),
              kind="revolute", axis="X", range=(0, 95))
    parts.extend([door_l, door_r, hood])
    return s3d.assembly("sd_bbq_smoker_gas_grill_four_burner", *parts)
