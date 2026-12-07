"""Heirloom walnut armoire with bracket feet, raised-panel doors and stepped crown."""
import sand3d as s3d

W, D, H = 1080, 560, 1960
WALNUT = ("walnut", "#5A3A22")
DARK = ("walnut", "#432817")
BRASS = ("brass", "#CFA13E")


def _box(name, w, d, h, x=0, y=0, z=0, mat=WALNUT, bevel=0):
    ob = s3d.box(name, w, d, h)
    if bevel:
        ob = s3d.chamfer(ob, bevel)
    return s3d.at(s3d.material(ob, *mat), x=x, y=y, z=z)


def build():
    parts = []
    for sx, tx in ((-1, "l"), (1, "r")):
        for sy, ty in ((-1, "f"), (1, "b")):
            foot = s3d.loft(f"carved_bracket_foot_{tx}{ty}",
                s3d.at(s3d.rect(90, 90, chamfer=12), x=sx * 455, y=sy * 215, z=0),
                s3d.at(s3d.rect(130, 130, chamfer=16), x=sx * 435, y=sy * 195, z=110))
            parts.append(s3d.material(foot, *WALNUT))
    left = _box("upper_left_side", 30, 560, 1500, x=-525, z=360)
    right = _box("upper_right_side", 30, 560, 1500, x=525, z=360)
    parts += [left, right,
              _box("lower_drawer_left_side", 30, 500, 250, x=-525, z=110),
              _box("lower_drawer_right_side", 30, 500, 250, x=525, z=110),
              _box("armoire_back", 1020, 30, 1750, y=265, z=110),
              _box("lower_drawer_sill", 1020, 500, 20, z=110),
              _box("drawer_upper_rail", 1020, 500, 30, z=330),
              _box("upper_top_panel", 1020, 500, 30, z=1830)]
    for zz in (720, 1080, 1440):
        parts.append(_box(f"removable_look_shelf_{zz}", 1020, 500, 20, y=10, z=zz, bevel=3))
    drawer_parts = [
        _box("blanket_drawer_front", 1040, 30, 210, y=-255, z=130, bevel=6),
        _box("blanket_drawer_bottom", 980, 450, 16, y=5, z=140),
        _box("blanket_drawer_back", 980, 20, 170, y=220, z=156),
        _box("blanket_drawer_left", 20, 430, 170, x=-480, y=5, z=156),
        _box("blanket_drawer_right", 20, 430, 170, x=480, y=5, z=156),
    ]
    for x in (-180, 180):
        drawer_parts.append(_box(f"blanket_drawer_brass_pull_{x}", 100, 20, 26,
                                 x=x, y=-270, z=220, mat=BRASS, bevel=6))
    drawer = s3d.group("drawer_bottom_group", *drawer_parts)
    s3d.joint("drawer_bottom", drawer, on=s3d.bbox(left, "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 360))
    parts.append(drawer)
    for sx, tag, axis in ((-1, "l", "-Z"), (1, "r", "Z")):
        cx = sx * 255
        door_parts = [
            _box(f"door_{tag}_outer_stile", 70, 30, 1460, x=cx + sx * 220, y=-255, z=380, bevel=4),
            _box(f"door_{tag}_inner_stile", 70, 30, 1460, x=cx - sx * 220, y=-255, z=380, bevel=4),
            _box(f"door_{tag}_bottom_rail", 370, 30, 100, x=cx, y=-255, z=380, bevel=4),
            _box(f"door_{tag}_top_rail", 370, 30, 100, x=cx, y=-255, z=1740, bevel=4),
            _box(f"door_{tag}_raised_panel", 370, 20, 1260, x=cx, y=-245, z=480, bevel=18),
            _box(f"door_{tag}_raised_field", 280, 16, 1120, x=cx, y=-261, z=550, bevel=22),
            _box(f"door_{tag}_ornate_keyplate", 44, 14, 120, x=sx * 70, y=-273, z=1080,
                 mat=BRASS, bevel=10),
            _box(f"door_{tag}_brass_pull", 24, 24, 70, x=sx * 70, y=-267, z=1105,
                 mat=BRASS, bevel=8),
        ]
        door = s3d.group(f"door_{tag}_group", *door_parts)
        parent = left if sx < 0 else right
        s3d.joint(f"door_{tag}", door,
                  on=s3d.bbox(parent, "-X-Z" if sx < 0 else "+X-Z"),
                  kind="revolute", axis=axis, range=(0, 105))
        parts.append(door)
    parts += [
        _box("crown_lower_step", 1040, 540, 30, z=1860, bevel=5),
        _box("crown_middle_step", 1060, 550, 40, z=1890, bevel=6),
        _box("crown_projecting_cornice", W, D, 60, z=1900, bevel=10),
    ]
    return s3d.assembly("armoire_walnut_classic", *parts)
