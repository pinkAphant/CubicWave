"""wardrobe_sliding_modern — 1600x620x2100 mm sliding-door wardrobe, walnut, hanging bay + shelf tower."""
import sand3d as s3d

WALNUT = ("walnut", "#5C3B22")
LEAF = ("walnut", "#684429")
CHROME = ("chrome", "#C7CFD6")
ALU = ("aluminium", "#B8C0C7")
MIRROR = ("glass", "#C9D8E0")

W, D, H = 1600, 620, 2100
T = 25


def _door(name, panel_kind, panel_color, x, yc):
    frame_t = 30
    top = s3d.material(s3d.box(name + "_frame_top", 800, 20, 56), *ALU)
    top = s3d.at(top, x=x, y=yc, z=2006)
    bot = s3d.material(s3d.box(name + "_frame_bot", 800, 16, 30), *ALU)
    bot = s3d.at(bot, x=x, y=yc, z=64)
    left = s3d.material(s3d.box(name + "_frame_l", frame_t, 20, 1924), *ALU)
    left = s3d.at(left, x=x - 400 + frame_t // 2 + 4, y=yc, z=86)
    right = s3d.material(s3d.box(name + "_frame_r", frame_t, 20, 1924), *ALU)
    right = s3d.at(right, x=x + 400 - frame_t // 2 - 4, y=yc, z=86)
    panel = s3d.material(s3d.box(name + "_panel", 748, 12, 1920), panel_kind, panel_color)
    panel = s3d.at(panel, x=x, y=yc, z=94)
    return s3d.group(name + "_group", top, bot, left, right, panel)


def build():
    plinth = s3d.at(s3d.material(s3d.box("plinth", W, D, 60), *WALNUT), z=0)
    side_l = s3d.at(s3d.material(s3d.box("side_l", T, D, 2040), *WALNUT), x=-(W // 2 - T // 2), z=60)
    side_r = s3d.at(s3d.material(s3d.box("side_r", T, D, 2040), *WALNUT), x=(W // 2 - T // 2), z=60)
    back = s3d.at(s3d.material(s3d.box("back", W - 2 * T + 6, 16, 1982), *WALNUT), y=292, z=70)
    top = s3d.at(s3d.material(s3d.box("top", W - 2 * T - 8, 600, 40), *WALNUT), z=2056)
    partition = s3d.at(s3d.material(s3d.box("partition", T, 560, 2020), *WALNUT), x=0, z=70)

    shelves = []
    top_shelf = s3d.at(s3d.material(s3d.box("bay_top_shelf", 768, 540, 20), *WALNUT), x=-396, z=1980)
    shelves.append(top_shelf)
    with s3d.facets(12):
        rod = s3d.at(s3d.material(s3d.cylinder("bay_rod", 28, 780), *CHROME),
                     ry=90, x=-782, z=1666)
    shelves.append(rod)
    for i, z in enumerate((100, 480, 860, 1240, 1620)):
        sh = s3d.at(s3d.material(s3d.box("tower_shelf_%d" % i, 772, 540, 20), *WALNUT),
                    x=396, z=z)
        shelves.append(sh)

    dl = _door("door_slide_l", *LEAF, x=-400, yc=-296)
    dr = _door("door_slide_r", *MIRROR, x=400, yc=-282)
    s3d.joint("door_slide_l", dl, on=s3d.bbox(top, "-Y-Z"), kind="prismatic", axis="X", range=(0, 740))
    s3d.joint("door_slide_r", dr, on=s3d.bbox(top, "-Y-Z"), kind="prismatic", axis="-X", range=(0, 740))

    return s3d.assembly("wardrobe_sliding_modern", plinth, side_l, side_r, back, top,
                        partition, *shelves, dl, dr)
