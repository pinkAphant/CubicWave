"""station_attendant_booth_kiosk — 1640x1640x2480 mm island attendant booth.

Lower painted_metal (#eae8e0) steel panels with a pass-through drawer, 360-degree
glass (#d8eef4) upper windows, hinged door, and an overhanging roof fascia.
"""
import sand3d as s3d

METAL = ("painted_metal", "#eae8e0")
GLASS = ("glass", "#d8eef4")
DARK = ("painted_metal", "#2e3238")
STEEL = ("brushed_steel", "#a8abb0")

W, D, H = 1640, 1640, 2480


def build():
    parts = []
    # floor slab
    parts.append(s3d.material(s3d.box("booth_floor", W, D, 60), *DARK))

    # lower steel panels (z 60..1000) with a pass-through opening on the front (-Y)
    panel_h = 940
    front = s3d.at(s3d.box("panel_front", W - 120, 60, panel_h), y=-(D / 2 - 60), z=60)
    front = s3d.cut(front, s3d.at(s3d.box("pass_cut", 700, 200, 420), y=-(D / 2 - 60), z=620))
    parts.append(s3d.material(front, *METAL))
    parts.append(s3d.material(
        s3d.at(s3d.box("panel_back", W - 120, 60, panel_h), y=(D / 2 - 60), z=60), *METAL))
    parts.append(s3d.material(
        s3d.at(s3d.box("panel_left", 60, D - 240, panel_h), x=-(W / 2 - 60), z=60), *METAL))
    parts.append(s3d.material(
        s3d.at(s3d.box("panel_right", 60, D - 240, panel_h), x=(W / 2 - 60), z=60), *METAL))

    # pass-through drawer: steel tray + chrome pull handle
    parts.append(s3d.material(
        s3d.at(s3d.box("pass_drawer_tray", 660, 220, 40), y=-(D / 2 - 100), z=620), *STEEL))
    parts.append(s3d.material(
        s3d.at(s3d.box("pass_drawer_pull", 200, 30, 30), y=-(D / 2 - 200), z=640), *STEEL))

    # corner posts (z 1000..2300)
    for i, (px, py) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"corner_post_{i}", 80, 80, 1300),
                   x=px * (W / 2 - 100), y=py * (D / 2 - 100), z=1000), *METAL))

    # 360-degree upper glass windows (z 1000..2300)
    parts.append(s3d.material(
        s3d.at(s3d.box("glass_front", W - 280, 20, 1300), y=-(D / 2 - 100), z=1000), *GLASS))
    parts.append(s3d.material(
        s3d.at(s3d.box("glass_back", W - 280, 20, 1300), y=(D / 2 - 100), z=1000), *GLASS))
    parts.append(s3d.material(
        s3d.at(s3d.box("glass_left", 20, D - 280, 1300), x=-(W / 2 - 100), z=1000), *GLASS))
    parts.append(s3d.material(
        s3d.at(s3d.box("glass_right", 20, D - 280, 1300), x=(W / 2 - 100), z=1000), *GLASS))

    # hinged door on the front panel
    door = s3d.at(s3d.box("door_leaf", 760, 40, 2000), x=-200, y=-(D / 2 - 30), z=60)
    door = s3d.material(door, *METAL)
    handle = s3d.material(
        s3d.at(s3d.box("door_handle", 30, 60, 160), x=120, y=-(D / 2 - 30), z=1000), *STEEL)
    door = s3d.group("door_hinge_group", door, handle)
    s3d.joint("door_hinge", door, on=s3d.bbox(parts[1], "-X-Z"),
              kind="revolute", axis="Z", range=(0, 100))
    parts.append(door)

    # overhanging roof fascia (z 2300..2480)
    parts.append(s3d.material(
        s3d.at(s3d.box("roof_fascia", W, D, 180), z=2300), *METAL))
    parts.append(s3d.material(
        s3d.at(s3d.box("roof_cap", W - 200, D - 200, 40), z=2440), *DARK))

    return s3d.assembly("station_attendant_booth_kiosk", *parts)
