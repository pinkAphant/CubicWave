"""wardrobe_double_pine — 1120x580x2000 mm double-door pine wardrobe with shelf, rod, shoe shelf."""
import sand3d as s3d

PINE = ("pine", "#C59B65")
BRASS = ("brass", "#C99C3D")
CHROME = ("chrome", "#C7CFD6")

W, D, H = 1120, 580, 2000
T = 24


def build():
    plinth = s3d.at(s3d.material(s3d.box("plinth", W, D, 80), *PINE), z=0)
    side_l = s3d.at(s3d.material(s3d.box("side_l", T, D, 1832), *PINE), x=-(W // 2 - T // 2), z=76)
    side_r = s3d.at(s3d.material(s3d.box("side_r", T, D, 1832), *PINE), x=(W // 2 - T // 2), z=76)
    back = s3d.at(s3d.material(s3d.box("back", W - 2 * T - 4, 16, 1844), *PINE), y=278, z=76)
    top = s3d.at(s3d.material(s3d.box("top", W - 2 * T - 8, 580, 40), *PINE), z=1912)
    bottom = s3d.at(s3d.material(s3d.box("bottom", W - 2 * T - 16, 532, 30), *PINE), z=76)
    shelf = s3d.at(s3d.material(s3d.box("upper_shelf", W - 2 * T - 16, 532, 20), *PINE), z=1610)
    shoe = s3d.at(s3d.material(s3d.box("shoe_shelf", W - 2 * T - 16, 532, 20), *PINE), z=320)
    crown = s3d.box("crown", W, D - 8, 52)
    crown = s3d.chamfer(crown, 15)
    crown = s3d.material(crown, *PINE)
    crown = s3d.at(crown, z=1948)
    with s3d.facets(12):
        rod = s3d.at(s3d.material(s3d.cylinder("closet_rod", 28, 1080), *CHROME),
                     ry=90, x=-540, z=1516)

    doors = []
    for sx, name in ((-1, "door_l"), (1, "door_r")):
        panel = s3d.box(name, 532, 25, 1792)
        recess = s3d.at(s3d.box("recess_tool", 380, 12, 1400), y=-2)
        panel = s3d.cut(panel, recess)
        panel = s3d.material(panel, *PINE)
        panel = s3d.at(panel, x=sx * 266, y=-272.5, z=84)
        inset = s3d.at(s3d.material(s3d.box("recess_panel", 388, 10, 1400), *PINE),
                       x=sx * 266, y=-276, z=80)
        knob = s3d.at(s3d.material(s3d.cylinder("brass_knob", 36, 8), *BRASS),
                      x=sx * 40, y=-281, z=1000, rx=90)
        door = s3d.group(name + "_group", panel, inset, knob)
        s3d.joint(name, door, on=s3d.bbox(side_l if sx < 0 else side_r, "-Y-Z"),
                  kind="revolute", axis="-Z" if sx < 0 else "Z", range=(0, 105))
        doors.append(door)

    return s3d.assembly("wardrobe_double_pine", plinth, side_l, side_r, back, top, bottom,
                        shelf, shoe, crown, rod, *doors)
