"""wardrobe_single_oak — 640x580x1980 mm single-door oak wardrobe with hat shelf and garment rod."""
import sand3d as s3d

OAK = ("oak", "#A57849")
CHROME = ("chrome", "#C6CFD6")
STEEL = ("steel", "#34383D")

W, D, H = 640, 580, 1980
T = 24


def build():
    plinth = s3d.at(s3d.material(s3d.box("plinth", W, D, 80), *OAK), z=0)
    side_l = s3d.at(s3d.material(s3d.box("side_l", T, D, 1820), *OAK), x=-(W // 2 - T // 2), z=76)
    side_r = s3d.at(s3d.material(s3d.box("side_r", T, D, 1820), *OAK), x=(W // 2 - T // 2), z=76)
    back = s3d.at(s3d.material(s3d.box("back", W - 2 * T - 8, 16, 1780), *OAK), y=278, z=76)
    top = s3d.at(s3d.material(s3d.box("top", W - 16, 572, 40), *OAK), z=1892)
    bottom = s3d.at(s3d.material(s3d.box("bottom", W - 2 * T - 16, 532, 30), *OAK), z=76)
    shelf = s3d.at(s3d.material(s3d.box("hat_shelf", W - 2 * T - 16, 532, 20), *OAK), z=1600)
    cornice = s3d.box("cornice", W, D, 52)
    cornice = s3d.chamfer(cornice, 12)
    cornice = s3d.material(cornice, *OAK)
    cornice = s3d.at(cornice, z=1928)
    with s3d.facets(8):
        rod = s3d.at(s3d.material(s3d.cylinder("garment_rod", 28, 600), *CHROME),
                     ry=90, x=-300, z=1506)

    panel = s3d.box("door_main", 596, 25, 1792)
    recess = s3d.at(s3d.box("recess_tool", 420, 12, 1400), y=-2)
    panel = s3d.cut(panel, recess)
    panel = s3d.material(panel, *OAK)
    panel = s3d.at(panel, y=-272.5, z=84)
    inset = s3d.at(s3d.material(s3d.box("recess_panel", 428, 10, 1400), *OAK),
                   y=-276, z=80)
    handle = s3d.at(s3d.material(s3d.cylinder("steel_handle", 24, 10), *STEEL),
                    x=240, y=-280, z=1000, rx=90)
    door = s3d.group("door_main_group", panel, inset, handle)
    s3d.joint("door_main", door, on=s3d.bbox(side_r, "-Y-Z"), kind="revolute", axis="-Z", range=(0, 105))

    return s3d.assembly("wardrobe_single_oak", plinth, side_l, side_r, back, top, bottom,
                        shelf, cornice, rod, door)
