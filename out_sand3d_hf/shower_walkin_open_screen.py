"""Doorless curbless walk-in shower with fixed splash screen 1500x920x2120mm."""
import sand3d as s3d

W, D, H = 1500, 920, 2120
CONCRETE = ("concrete", "#B8BBB8")
STEEL = ("brushed_steel", "#A8B0B6")
TILE = ("ceramic", "#E5E8E7")
BLACK = ("steel", "#2B2F34")
GLASS = ("glass", "#D8ECEF")


def build():
    tray = s3d.box("curbless_tray", W, D, 24)
    slope = s3d.at(s3d.box("slope_tool", W - 40, D - 40, 14), z=10)
    tray = s3d.cut(tray, slope)
    s3d.material(tray, *CONCRETE)
    s3d.at(tray, z=0)
    slot = s3d.at(s3d.material(s3d.box("linear_slot_drain", 600, 60, 12), *STEEL), y=250, z=8)

    back = s3d.box("tiled_wall_back", W, 60, H - 24)
    for i in range(-4, 5):
        g = s3d.at(s3d.box(f"groove_b_{i}", 8, 10, H - 24), x=i * 160, y=397)
        back = s3d.cut(back, g)
    s3d.material(back, *TILE)
    s3d.at(back, y=430, z=24)
    left = s3d.box("tiled_wall_left", 60, 850, H - 24)
    for i in range(-2, 3):
        g = s3d.at(s3d.box(f"groove_l_{i}", 10, 8, H - 24), x=-685, y=i * 160)
        left = s3d.cut(left, g)
    s3d.material(left, *TILE)
    s3d.at(left, x=-720, y=-30, z=24)

    riser = s3d.at(s3d.material(s3d.cylinder("black_riser", 24, 1500), *BLACK),
                   x=0, y=390, z=600)
    head = s3d.at(s3d.material(s3d.cylinder("rainfall_head", 240, 20), *BLACK),
                  x=0, y=330, z=2040)

    shelves = []
    for i, z in enumerate((1100, 1400)):
        sh = s3d.box(f"recessed_shelf_{i}", 300, 60, 12)
        cav = s3d.at(s3d.box(f"shelf_cav_{i}", 260, 60, 110), z=z - 110)
        sh = s3d.cut(sh, cav)
        s3d.material(sh, *TILE)
        s3d.at(sh, x=-300, y=395, z=z)
        shelves.append(sh)

    # fixed glass splash screen at the left, braced by an overhead stabilizer bar
    screen = s3d.at(s3d.material(s3d.box("splash_screen", 16, 820, 2040), *GLASS),
                    x=-704, z=28)
    stab = s3d.at(s3d.material(s3d.cylinder("stabilizer_bar", 20, 820), *STEEL),
                  x=-690, y=410, z=2074, rx=90)

    return s3d.assembly("shower_walkin_open_screen",
                        tray, slot, back, left, riser, head, *shelves, screen, stab)
