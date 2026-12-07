"""1900x4780x1520 mm 1990s highway patrol interceptor seated at z=0."""
import sand3d as s3d

WIDTH = 1900
DEPTH = 4780
HEIGHT = 1520

DARK_BODY = ("painted_metal", "#22262C")
WHITE_DOOR = ("painted_metal", "#EAE8E0")
STEEL = ("steel", "#2E3238")
TIRE_MAT = ("rubber", "#1E2024")
CHROME = ("chrome", "#CFD6DC")
GLASS_MAT = ("glass", "#9AC4D8")
RED_LIGHT = ("light", "#FF3838")
BLUE_LIGHT = ("light", "#3888FF")
SPOT_LIGHT = ("light", "#FFF0C8")


def build():
    parts = []
    # Four patrol tires seated at z=0 + steelie rims
    with s3d.facets(14):
        for i, (sx, wy) in enumerate(((-1, -1440), (1, -1440), (-1, 1420), (1, 1420))):
            tx = sx * (WIDTH // 2 - 120)
            tire = s3d.at(s3d.material(s3d.cylinder("patrol_tire_%d" % i, 660, 240), *TIRE_MAT), x=tx - 120, y=wy, z=330, ry=90)
            rim = s3d.at(s3d.material(s3d.cylinder("patrol_rim_%d" % i, 420, 232), *CHROME), x=tx - 116, y=wy, z=330, ry=90)
            parts.extend([tire, rim])

    # Lower body tub, hood, trunk, and white patrol doors
    chassis = s3d.at(s3d.material(s3d.box("patrol_chassis", 1720, 4420, 200), *DARK_BODY), z=180)
    hood = s3d.at(s3d.material(s3d.chamfer(s3d.box("patrol_hood", 1840, 1420, 460), 22), *DARK_BODY), y=-1540, z=340)
    trunk = s3d.at(s3d.material(s3d.chamfer(s3d.box("patrol_trunk", 1840, 1420, 480), 22), *DARK_BODY), y=1680, z=340)
    doors_mid = s3d.at(s3d.material(s3d.box("patrol_white_doors", 1860, 1740, 480), *WHITE_DOOR), y=80, z=340)
    cabin = s3d.at(s3d.material(s3d.wedge("patrol_greenhouse", 1580, 2020, 520, top=1420), *GLASS_MAT), y=140, z=820)
    roof = s3d.at(s3d.material(s3d.chamfer(s3d.box("patrol_roof", 1520, 1440, 64), 16), *WHITE_DOOR), y=140, z=1320)
    parts.extend([chassis, hood, trunk, doors_mid, cabin, roof])

    # Front steel PIT push-bar
    for i, sx in enumerate((-1, 1)):
        upright = s3d.at(s3d.material(s3d.box("pit_upright_%d" % i, 56, 140, 460), *STEEL), x=sx * 360, y=-2320, z=280)
        parts.append(upright)
    for i, bz in enumerate((420, 620)):
        cross = s3d.at(s3d.material(s3d.box("pit_crossbar_%d" % i, 840, 56, 48), *STEEL), y=-2360, z=bz)
        parts.append(cross)

    # Roof red/blue strobe lightbar + A-pillar spotlight pod
    bar_mount = s3d.at(s3d.material(s3d.box("lightbar_mount", 1220, 220, 44), *STEEL), y=40, z=1384)
    strobe_r = s3d.at(s3d.material(s3d.box("strobe_red", 520, 240, 92), *RED_LIGHT), x=-324, y=40, z=1428)
    strobe_b = s3d.at(s3d.material(s3d.box("strobe_blue", 520, 240, 92), *BLUE_LIGHT), x=324, y=40, z=1428)
    strobe_c = s3d.at(s3d.material(s3d.box("strobe_center", 120, 228, 84), *CHROME), x=0, y=40, z=1428)
    with s3d.facets(12):
        spot_stalk = s3d.at(s3d.material(s3d.box("spotlight_stalk", 140, 28, 28), *STEEL), x=-790, y=-760, z=1030)
        spot = s3d.at(s3d.material(s3d.sphere("a_pillar_spotlight", 130), *SPOT_LIGHT), x=-860, y=-760, z=980)
    parts.extend([bar_mount, strobe_r, strobe_b, strobe_c, spot_stalk, spot])

    return s3d.assembly("roadtrip_enforcer_police_cruiser", *parts)
