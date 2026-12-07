"""Alcove bath and shower surround with recessed niches and sliding curtain."""
import sand3d as s3d

W, D, H = 1700, 780, 2120
WHITE = ("ceramic", "#F5F6F7")
TILE = ("ceramic", "#EAECEB")
CHROME = ("chrome", "#CFD6DD")
FABRIC = ("fabric", "#DDE5EA")


def build():
    base = s3d.box("alcove_tub_base", W, D, 540)
    with s3d.facets(12):
        bowl = s3d.loft("hollow_bathtub_bowl_tool",
                        s3d.at(s3d.ellipse(1270, 480), z=100),
                        s3d.at(s3d.ellipse(1530, 650), z=550))
        base = s3d.cut(base, bowl)
    parts = [s3d.at(s3d.material(base, *WHITE), z=0)]
    back = s3d.box("three_wall_back_surround", W, 100, H - 540)
    for x, tag in ((-400, "l"), (400, "r")):
        niche = s3d.at(s3d.box(f"shampoo_niche_tool_{tag}", 320, 90, 320), x=x, y=45, z=580)
        back = s3d.cut(back, niche)
    for x in range(-750, 751, 250):
        back = s3d.cut(back, s3d.at(s3d.box("vertical_tile_grout_tool", 8, 12, H - 540), x=x, y=-46))
    parts.append(s3d.at(s3d.material(back, *TILE), y=340, z=540))
    for sx, tag in ((-1, "l"), (1, "r")):
        wall = s3d.box(f"tile_side_wall_{tag}", 60, 680, H - 540)
        for y in range(-250, 251, 170):
            wall = s3d.cut(wall, s3d.at(s3d.box("side_tile_grout_tool", 12, 8, H - 540), x=sx * 26, y=y))
        parts.append(s3d.at(s3d.material(wall, *TILE), x=sx * 820, y=-50, z=540))
    rod = s3d.at(s3d.material(s3d.cylinder("chrome_tension_rod", 30, 1660), *CHROME), x=-830, z=2000, ry=90)
    parts.append(rod)
    pleats = []
    for i in range(8):
        x = -790 + i * 76
        y = -360 + (8 if i % 2 else -8)
        pleats.append(s3d.at(s3d.material(s3d.box(f"curtain_pleat_{i}", 82, 14, 1460), *FABRIC), x=x, y=y, z=520))
    curtain = s3d.group("pleated_shower_curtain", *pleats)
    s3d.joint("shower_curtain_slide", curtain, on=s3d.bbox(rod, "+X"), kind="prismatic", axis="X", range=(0, 1050))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("angled_showerhead", 170, 30), *CHROME), x=-700, y=150, z=1930, ry=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shower_valve_handle", 90, 24), *CHROME), x=-812, y=80, z=1050, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tub_drain", 70, 12), *CHROME), x=600, z=100))
    parts.append(s3d.material(s3d.wire("shower_arm", [(-790, 150, 1960), (-700, 150, 1960)], 26), *CHROME))
    parts.append(s3d.material(s3d.wire("chrome_tub_spout", [(-790, 0, 450), (-650, 0, 450), (-620, 0, 420)], 34), *CHROME))
    return s3d.assembly("bathtub_alcove_shower_combo_1700", *parts, curtain)
