"""Bench-style floor sandblasting cabinet with hopper, window, glove ports, and dust port."""
import sand3d as s3d

RED = ("painted_metal", "#C83428")
STEEL = ("steel", "#343A40")
GLASS = ("glass", "#D8EEF4")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    for sx in (-420, 420):
        for sy in (-260, 260):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 48, 48, 420), *STEEL), x=sx, y=sy, z=0))

    body = s3d.at(s3d.material(s3d.box("cabinet_body", 960, 640, 720), *RED), z=420)
    parts.append(body)

    hopper = s3d.at(s3d.material(s3d.wedge("hopper_top", 960, 640, 380, top=240), *RED), z=1140)
    parts.append(hopper)

    with s3d.facets(10):
        dust_port = s3d.at(s3d.material(s3d.cylinder("dust_port", 110, 140), *STEEL), x=480, y=120, z=820, ry=90)
        parts.append(dust_port)

    win_frame = s3d.at(s3d.material(s3d.box("window_frame", 420, 24, 260), *STEEL), x=-120, y=-328, z=720)
    win_glass = s3d.at(s3d.material(s3d.box("viewing_glass", 360, 12, 200), *GLASS), x=-120, y=-334, z=750)
    parts.extend([win_frame, win_glass])

    for gx in (-260, 20):
        port = s3d.at(s3d.material(s3d.cylinder(f"glove_port_{gx}", 140, 48), *RUBBER), x=gx, y=-320, z=520, rx=90)
        parts.append(port)

    door_panel = s3d.at(s3d.material(s3d.box("service_door", 220, 24, 480), *STEEL), x=320, y=-332, z=480)
    door_handle = s3d.at(s3d.material(s3d.box("door_handle", 24, 32, 80), *RUBBER), x=240, y=-352, z=680)
    door_grp = s3d.group("door_hinge_group", door_panel, door_handle)
    s3d.joint("door_hinge", door_grp, on=s3d.bbox(body, "+X-Y"), axis="Z", range=(0, 105))
    parts.append(door_grp)

    return s3d.assembly("shop_sandblaster_cabinet", *parts)
