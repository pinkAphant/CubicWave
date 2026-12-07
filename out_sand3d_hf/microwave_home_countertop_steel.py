"""Countertop brushed-steel microwave with hinged door and turntable 520x400x310mm."""
import sand3d as s3d

W, D, H = 520, 400, 310
STEEL = ("brushed_steel", "#B8C0C6")
RUBBER = ("rubber", "#24272B")
GLASS = ("glass", "#1E242A")
TURNTABLE = ("glass", "#D6E7EC")
DARK = ("plastic", "#3A4046")
LED = ("light", "#6BE5A0")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    p = []
    with s3d.facets(10):
        for sx, tx in ((-1, "l"), (1, "r")):
            for sy, ty in ((-1, "f"), (1, "b")):
                foot = s3d.cylinder(f"rubber_foot_{tx}{ty}", 40, 12)
                p.append(s3d.at(s3d.material(foot, *RUBBER),
                                x=sx * 210, y=sy * 150, z=0))
    body = _b("outer_body", W, D, H - 12, STEEL, z=12)
    cavity_tool = _b("cavity_cut", 340, 220, 230, DARK, x=-70, y=-100, z=40)
    body = s3d.cut(body, cavity_tool)
    p.append(body)
    with s3d.facets(14):
        plate = s3d.cylinder("turntable_plate", 260, 8)
        p.append(s3d.at(s3d.material(plate, *TURNTABLE), x=-70, z=44))
    # right touchpad control strip, embedded 1 mm proud of the front face
    p.append(_b("control_strip", 118, 20, 250, DARK, x=182, y=-191, z=40))
    p.append(_b("led_screen", 70, 10, 34, LED, x=182, y=-197, z=236))
    p.append(_b("door_release_button", 40, 10, 20, DARK, x=182, y=-197, z=110))
    # left-hinged framed dark-glass door, recessed 4 mm behind the front face
    door = []
    st, w, h, z0 = 24, 360, 250, 30
    cx = -70
    for sx, tag in ((-1, "l"), (1, "r")):
        door.append(_b(f"door_frame_{tag}", st, 20, h, STEEL,
                       x=cx + sx * (w / 2 - st / 2), y=-186, z=z0))
    for tag, z in (("top", z0 + h - st), ("bottom", z0)):
        door.append(_b(f"door_rail_{tag}", w - 2 * st, 20, st, STEEL,
                       x=cx, y=-186, z=z))
    door.append(_b("door_glass", w - 2 * st - 8, 16, h - 2 * st - 8,
                   GLASS, x=cx, y=-184, z=z0 + st + 4))
    door = s3d.group("microwave_door_leaf", *door)
    s3d.joint("microwave_door", door, on=s3d.bbox(body, "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    return s3d.assembly("microwave_home_countertop_steel", *p, door)
