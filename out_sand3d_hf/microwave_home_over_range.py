"""760mm over-the-range wall-mount microwave/exhaust combo 760x400x430mm."""
import sand3d as s3d

W, D, H = 760, 400, 430
STEEL = ("brushed_steel", "#B4BCC2")
GLASS = ("glass", "#1E242A")
TURNTABLE = ("glass", "#D6E7EC")
DARK = ("plastic", "#3A4046")
LED = ("light", "#6BE5A0")
LAMP = ("light", "#FFE8BA")
ALU = ("aluminium", "#9AA3AA")
CHROME = ("chrome", "#D0D7DE")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    p = []
    body = _b("outer_housing", W, D, H - 14, STEEL, z=14)
    cavity_tool = _b("cavity_cut", 520, 240, 270, DARK, x=-70, y=-90, z=124)
    body = s3d.cut(body, cavity_tool)
    p.append(body)
    with s3d.facets(14):
        plate = s3d.cylinder("turntable_platter", 320, 8)
        p.append(s3d.at(s3d.material(plate, *TURNTABLE), x=-70, z=130))
    # underside exhaust grilles + warm task lamps (protruding below the housing)
    for sx, tx in ((-1, "l"), (1, "r")):
        grille = _b(f"vent_grille_{tx}", 220, 260, 14, ALU, x=sx * 180, y=20, z=0)
        for i in range(4):
            grille = s3d.cut(grille, _b(
                f"grille_slot_{tx}_{i}", 180, 30, 18, ALU,
                x=sx * 180, y=-60 + i * 60, z=-2))
        p.append(grille)
        p.append(_b(f"task_lamp_{tx}", 90, 60, 14, LAMP, x=sx * 180, y=-140, z=0))
    # right keypad strip with digital screen, embedded 1 mm proud of the front face
    p.append(_b("keypad_strip", 116, 20, 300, DARK, x=304, y=-191, z=100))
    p.append(_b("digital_screen", 76, 10, 40, LED, x=304, y=-197, z=330))
    # wide dark-glass door with stainless tubular pull handle, recessed 4 mm
    door = []
    st, w, h, z0, cx = 28, 600, 330, 50, -70
    for sx, tag in ((-1, "l"), (1, "r")):
        door.append(_b(f"door_frame_{tag}", st, 20, h, STEEL,
                       x=cx + sx * (w / 2 - st / 2), y=-186, z=z0))
    for tag, z in (("top", z0 + h - st), ("bottom", z0)):
        door.append(_b(f"door_rail_{tag}", w - 2 * st, 20, st, STEEL,
                       x=cx, y=-186, z=z))
    door.append(_b("door_glass", w - 2 * st - 8, 16, h - 2 * st - 8,
                   GLASS, x=cx, y=-184, z=z0 + st + 4))
    with s3d.facets(12):
        handle = s3d.cylinder("door_pull_handle", 24, 260)
        door.append(s3d.at(s3d.material(handle, *CHROME),
                           x=-357, y=-186, z=85))
    door = s3d.group("microwave_door_leaf", *door)
    s3d.joint("microwave_door", door, on=s3d.bbox(body, "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    return s3d.assembly("microwave_home_over_range", *p, door)
