"""900x900 corner walk-in glass shower with hinged pivot door 920x920x2140mm."""
import sand3d as s3d

W = 920
CERAMIC = ("ceramic", "#F4F5F6")
TILE = ("ceramic", "#E6EAEB")
GLASS = ("glass", "#D8ECEF")
CHROME = ("chrome", "#CFD6DD")


def build():
    tray = s3d.box("shower_tray", W, W, 90)
    basin = s3d.at(s3d.box("basin_tool", 840, 840, 45), z=45)
    tray = s3d.cut(tray, basin)
    s3d.material(tray, *CERAMIC)
    s3d.at(tray, z=0)

    walls = []
    back = s3d.box("tile_wall_back", W, 60, 2050)
    for i in range(-2, 3):
        g = s3d.at(s3d.box(f"groove_b_{i}", 8, 10, 2050), x=i * 180, y=397)
        back = s3d.cut(back, g)
    s3d.material(back, *TILE)
    s3d.at(back, y=430, z=90)
    walls.append(back)
    side = s3d.box("tile_wall_side", 60, 850, 2050)
    for i in range(-2, 3):
        g = s3d.at(s3d.box(f"groove_s_{i}", 10, 8, 2050), x=397, y=i * 180)
        side = s3d.cut(side, g)
    s3d.material(side, *TILE)
    s3d.at(side, x=430, y=-30, z=90)
    walls.append(side)

    niche = s3d.at(s3d.material(s3d.box("soap_niche", 300, 40, 200), *TILE), x=200, y=395, z=1200)
    with s3d.facets(12):
        mixer = s3d.at(s3d.material(s3d.cylinder("mixer_valve", 60, 40), *CHROME),
                       x=-200, y=400, z=1100, rx=90)
        riser = s3d.at(s3d.material(s3d.cylinder("shower_riser", 24, 1420), *CHROME),
                       x=-200, y=390, z=600)
        head = s3d.at(s3d.material(s3d.cylinder("rainfall_head", 220, 20), *CHROME),
                      x=-200, y=330, z=2020)
    with s3d.facets(16):
        drain = s3d.at(s3d.material(s3d.cylinder("drain_cover", 120, 8), *CHROME), z=41)
    with s3d.facets(10):
        pin = s3d.at(s3d.material(s3d.cylinder("door_pivot_pin", 30, 120), *CHROME),
                     x=-420, y=-445, z=90)

    # fixed left glass panel at -X in chrome U-channel
    chan = s3d.at(s3d.material(s3d.box("u_channel_fixed", 14, 760, 2040), *CHROME),
                  x=-443, z=90)
    fixed = s3d.at(s3d.material(s3d.box("fixed_glass_panel", 14, 840, 1956), *GLASS),
                  x=-434, z=170)

    # hinged front door with bottom pivot pin standing on the tray
    door_glass = s3d.box("door_glass", 800, 14, 1956)
    s3d.material(door_glass, *GLASS)
    s3d.at(door_glass, x=-20, y=-453, z=170)
    pull = s3d.at(s3d.material(s3d.cylinder("door_pull_bar", 26, 1700), *CHROME),
                  x=350, y=-447, z=300)
    door = s3d.group("shower_door_leaf", door_glass, pull, pin)
    s3d.joint("shower_door", door, on=s3d.bbox(chan, "-X-Y-Z"),
              kind="revolute", axis="-Z", range=(0, 100))

    return s3d.assembly("shower_walkin_corner_900_hinged",
                        tray, drain, *walls, niche, mixer, riser, head, chan, fixed, door)
