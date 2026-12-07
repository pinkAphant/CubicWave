"""1200x900 rectangular walk-in shower with sliding barn-roller glass door."""
import sand3d as s3d

W, D, H = 1220, 920, 2140
CERAMIC = ("ceramic", "#F4F5F6")
TILE = ("ceramic", "#ECEEEB")
STEEL = ("steel", "#2B2F34")
GLASS = ("glass", "#D8ECEF")
CHROME = ("chrome", "#CFD6DD")


def build():
    tray = s3d.box("curb_pan", W, D, 85)
    basin = s3d.at(s3d.box("basin_tool", 1140, 840, 40), z=45)
    tray = s3d.cut(tray, basin)
    s3d.material(tray, *CERAMIC)
    s3d.at(tray, z=0)
    drain = s3d.at(s3d.material(s3d.box("linear_drain", 700, 80, 12), *CHROME), y=280, z=43)

    walls = []
    back = s3d.box("tile_wall_back", W, 60, H - 85)
    for i in range(-3, 4):
        g = s3d.at(s3d.box(f"groove_b_{i}", 8, 10, H - 85), x=i * 180, y=397)
        back = s3d.cut(back, g)
    s3d.material(back, *TILE)
    s3d.at(back, y=430, z=85)
    walls.append(back)
    for sx, tag in ((-1, "left"), (1, "right")):
        wall = s3d.box(f"tile_wall_{tag}", 60, 850, H - 85)
        for i in range(-2, 3):
            g = s3d.at(s3d.box(f"groove_{tag}_{i}", 10, 8, H - 85), x=sx * 545, y=i * 180)
            wall = s3d.cut(wall, g)
        s3d.material(wall, *TILE)
        s3d.at(wall, x=sx * (W / 2 - 30), y=-30, z=85)
        walls.append(wall)

    with s3d.facets(10):
        column = s3d.at(s3d.material(s3d.cylinder("shower_column", 40, 1600), *STEEL),
                        x=-520, y=390, z=500)
        handle = s3d.at(s3d.material(s3d.cylinder("door_pull", 26, 500), *CHROME),
                        x=-15, y=-447, z=900)
    wand = s3d.wire("handheld_wand", [(-520, 372, 1580), (-520, 300, 1500)], 24)
    s3d.material(wand, *STEEL)
    with s3d.facets(8):
        hose = s3d.at(s3d.material(s3d.torus("wand_hose", 120, 10), *STEEL),
                      x=-520, y=330, z=1300)

    # top roller header rail across the front
    rail = s3d.at(s3d.material(s3d.box("roller_header", 1200, 40, 50), *STEEL),
                  y=-440, z=2086)
    # fixed right front panel standing on the curb
    fixed = s3d.at(s3d.material(s3d.box("fixed_front_panel", 500, 14, 1956), *GLASS),
                   x=295, y=-446, z=85)

    # left sliding door with twin top rollers and pull handle
    door_glass = s3d.box("sliding_door_glass", 500, 14, 2005)
    s3d.material(door_glass, *GLASS)
    s3d.at(door_glass, x=-275, y=-446, z=85)
    rollers = []
    with s3d.facets(10):
        for sx in (-450, -50):
            r = s3d.at(s3d.material(s3d.cylinder(f"roller_{sx}", 50, 30), *STEEL),
                       x=sx, y=-424, z=2076, rx=90)
            rollers.append(r)
    door = s3d.group("shower_door_slide_leaf", door_glass, *rollers, handle)
    s3d.joint("shower_door_slide", door, on=s3d.bbox(rail, "-Y-Z"),
              kind="prismatic", axis="X", range=(0, 560))

    return s3d.assembly("shower_walkin_rect_1200_sliding",
                        tray, drain, *walls, column, wand, hose, rail, fixed, door)
