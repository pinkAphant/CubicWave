"""bodega_deli_counter — 2000x960x1280 mm refrigerated deli service display counter."""
import sand3d as s3d

GREEN = ("painted_metal", "#264A3B")
CHROME = ("chrome", "#CDD4DA")
GLASS = ("glass", "#E0F2F6")
STEEL = ("brushed_steel", "#B8BFC6")
MARBLE = ("marble", "#EAE6DF")
GLOW = ("light", "#FFF6DC")
CHEESE = ("plastic", "#F2C14E")
MEAT = ("plastic", "#B03A3A")
SALAD = ("plastic", "#7FBF6A")
GOODS = [CHEESE, MEAT, SALAD]


def build():
    parts = []
    # pedestal with recessed stainless kick strip at the front bottom
    ped = s3d.at(s3d.box("deli_pedestal", 2000, 900, 740), y=20, z=0)
    parts.append(s3d.material(ped, *GREEN))
    parts.append(s3d.material(
        s3d.at(s3d.box("kick_strip", 1900, 50, 90), y=-455, z=0), *STEEL))
    # front bumper rail + legs
    parts.append(s3d.material(
        s3d.wire("bumper_rail", [(-980, -465, 210), (980, -465, 210)], 30), *CHROME))
    for sx in (-1, 1):
        parts.append(s3d.material(
            s3d.wire(f"bumper_leg_{sx}", [(sx * 980, -465, 210), (sx * 980, -428, 40)], 20), *CHROME))

    # lit interior deck on the pedestal top
    parts.append(s3d.material(
        s3d.at(s3d.box("lit_deck", 1960, 860, 20), y=10, z=740), *GLOW))
    # hotel pans with stepped food mounds
    for j in range(6):
        x = -790 + j * 316
        parts.append(s3d.material(
            s3d.at(s3d.box(f"hotel_pan_{j}", 280, 700, 60), x=x, y=20, z=760), *STEEL))
        kind, col = GOODS[j % 3]
        for k in range(3):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"food_{j}_{k}", 240 - k * 30, 640 - k * 30, 46),
                       x=x, y=20, z=814 + k * 40), kind, col))

    # tilted front glass pane (extruded profile, laid along X like a canopy pane)
    PROF = [(-436, 700), (-336, 1236), (-320, 1236), (-420, 700)]
    front = s3d.extrude("front_glass_pane", s3d.poly([(-zz, yy) for yy, zz in PROF]), 1940)
    front = s3d.at(front, ry=90, x=-970)
    parts.append(s3d.material(front, *GLASS, opacity=0.30))
    # side glass panes + chrome corner posts
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"side_glass_pane_{tag}", 14, 850, 488), x=sx * 993, y=10, z=756), *GLASS, opacity=0.30))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"side_frame_{tag}", 20, 30, 480), x=sx * 985, y=-395, z=758), *CHROME))

    # upper marble transaction ledge
    parts.append(s3d.material(
        s3d.at(s3d.box("marble_ledge", 2000, 240, 36), y=-350, z=1244), *MARBLE))

    # twin sliding framed glass service doors on the clerk side
    for x, tag, jaxis, jname in ((-490, "l", "X", "deli_rear_door_l"),
                                 (490, "r", "-X", "deli_rear_door_r")):
        st_t = s3d.at(s3d.box(f"serv_rail_t_{tag}", 872, 40, 44), x=x, y=460, z=1160)
        st_b = s3d.at(s3d.box(f"serv_rail_b_{tag}", 872, 40, 44), x=x, y=460, z=820)
        st_a = s3d.at(s3d.box(f"serv_stile_a_{tag}", 44, 40, 384), x=x - 458, y=460, z=820)
        st_b2 = s3d.at(s3d.box(f"serv_stile_b_{tag}", 44, 40, 384), x=x + 458, y=460, z=820)
        pane = s3d.at(s3d.box(f"serv_pane_{tag}", 872, 14, 296), x=x, y=460, z=864)
        frames = [s3d.material(p, *CHROME) for p in (st_t, st_b, st_a, st_b2)]
        pane = s3d.material(pane, *GLASS, opacity=0.30)
        leaf = s3d.group(f"serv_leaf_{tag}", *frames, pane)
        s3d.joint(jname, leaf, on=s3d.bbox(ped, "+Y-Z"),
                  kind="prismatic", axis=jaxis, range=(0, 820))
        parts.append(leaf)

    return s3d.assembly("bodega_deli_counter", *parts)
