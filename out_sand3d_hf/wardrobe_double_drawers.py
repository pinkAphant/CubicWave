"""Light-birch double wardrobe with two sliding drawers, 1160 x 600 x 2060 mm."""
import sand3d as s3d

W, D, H = 1160, 600, 2060
BIRCH = ("birch", "#E6E0D5")
OAK = ("oak", "#A47647")
CHROME = ("chrome", "#C5CDD3")
STEEL = ("brushed_steel", "#A4ACB2")


def _box(name, w, d, h, mat=BIRCH, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _drawer(name, z, height):
    body = _box(name + "_box", 1080, 516, height - 20, x=0, y=4, z=z + 10)
    front = _box(name + "_front", 1100, 24, height, y=-282, z=z)
    pull = s3d.material(s3d.wire(name + "_pull", [(-90, -294, z + height // 2),
                         (90, -294, z + height // 2)], 12), *STEEL)
    group = s3d.group(name + "_assembly", body, front, pull)
    return group


def build():
    plinth = _box("recessed_toe_plinth", 1080, 520, 70, y=20)
    sides = [_box(f"carcass_side_{tag}", 24, D, 1950, x=sx * 568, z=70)
             for sx, tag in ((-1, "l"), (1, "r"))]
    back = _box("carcass_back", 1112, 16, 1950, y=292, z=70)
    lower_floor = _box("drawer_section_floor", 1112, 568, 20, y=-8, z=70)
    drawer_divider = _box("drawer_section_divider", 1112, 568, 20, y=-8, z=315)
    drawer_top = _box("hanging_section_floor", 1112, 568, 20, y=-8, z=560)
    upper_top = _box("upper_carcass_top", 1112, 568, 40, y=-8, z=1980)
    crown = s3d.at(s3d.material(s3d.chamfer(s3d.box("oak_crown_cap", W, D, 40), 8), *OAK), z=2020)
    shelf = _box("upper_hat_shelf", 1110, 550, 20, y=-1, z=1790)
    with s3d.facets(12):
        rod = s3d.at(s3d.material(s3d.cylinder("chrome_hanging_rod", 28, 1112), *CHROME),
                     x=-556, y=0, z=1706, ry=90)

    drawers = []
    for name, z in (("drawer_bottom", 90), ("drawer_top", 330)):
        drawer = _drawer(name, z, 215)
        s3d.joint(name, drawer, on=s3d.bbox(drawer_divider, "-Y-Z"),
                  kind="prismatic", axis="-Y", range=(0, 380))
        drawers.append(drawer)

    doors = []
    for sx, name, axis in ((-1, "door_l", "-Z"), (1, "door_r", "Z")):
        panel = _box(name + "_panel", 544, 24, 1380, x=sx * 278, y=-282, z=590)
        inset = _box(name + "_raised_field", 420, 12, 1150, x=sx * 278, y=-294, z=705)
        handle = _box(name + "_handle", 18, 12, 180, STEEL, x=sx * 48, y=-294, z=1150)
        door = s3d.group(name + "_assembly", panel, inset, handle)
        s3d.joint(name, door, on=s3d.bbox(sides[0 if sx < 0 else 1], "-Y-Z"),
                  kind="revolute", axis=axis, range=(0, 105))
        doors.append(door)
    return s3d.assembly("wardrobe_double_drawers", plinth, *sides, back, lower_floor,
                        drawer_divider, drawer_top, upper_top, crown, shelf, rod, *drawers, *doors)
