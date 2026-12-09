"""DEC PDP-style minicomputer cabinet with hinged front door."""
import sand3d as s3d

CREAM = ("painted_metal", "#c6bfb0")
DARK = ("plastic", "#24262a")
LAMP = ("light", "#ff4422")

W, D, H = 680, 740, 1850


def build():
    parts = []
    # Cream steel frame (open front)
    parts.append(s3d.at(s3d.material(s3d.box("plinth", W, D, 60), *CREAM), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", W, 40, H - 60), *CREAM), y=D // 2 - 20, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_l", 40, D - 40, H - 60), *CREAM), x=-(W // 2 - 20), y=-20, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_r", 40, D - 40, H - 60), *CREAM), x=(W // 2 - 20), y=-20, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", W, D, 40), *CREAM), z=H - 40))

    # Upper console panel with toggle switches and register lamps
    parts.append(s3d.at(s3d.material(s3d.box("console_panel", W - 80, 60, 420), *DARK), y=-D // 2 + 30, z=1280))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"toggle_{i}", 24, 30, 60), *DARK), x=-200 + i * 80, y=-D // 2 + 10, z=1420))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"lamp_{i}", 40, 20, 40), *LAMP), x=-120 + i * 80, y=-D // 2 + 10, z=1560))

    # Lower vented door on revolute hinge
    door = s3d.at(s3d.material(s3d.box("cab_door", W - 80, 30, 1180), *CREAM), y=-D // 2 + 15, z=60)
    for i in range(6):
        door = s3d.cut(door, s3d.at(s3d.box(f"vent_{i}", 400, 60, 24), y=-D // 2 + 15, z=200 + i * 90))
    door = s3d.material(door, *CREAM)
    parts.append(s3d.joint("cab_front_door", door, on=s3d.bbox(parts[2], "+X-Z"), kind="revolute", axis="Z", range=(0, 100)))

    return s3d.assembly("tape_dec_minicomputer_cab", *parts)
