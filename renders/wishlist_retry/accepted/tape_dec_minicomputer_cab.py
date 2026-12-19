"""680x740x1850 mm DEC PDP-style minicomputer cabinet seated at z=0."""
import sand3d as s3d

CREAM = ("painted_metal", "#C6BFB0")
DARK = ("plastic", "#24262A")
LAMP = ("light", "#FF4422")


def build():
    parts = []
    # Cream steel frame (open front): back, two sides, top, bottom
    parts.append(s3d.material(s3d.at(s3d.box("cab_back", 680, 24, 1850), y=358, z=0), *CREAM))
    parts.append(s3d.material(s3d.at(s3d.box("cab_side_l", 24, 716, 1850), x=-328, y=-10, z=0), *CREAM))
    parts.append(s3d.material(s3d.at(s3d.box("cab_side_r", 24, 716, 1850), x=328, y=-10, z=0), *CREAM))
    parts.append(s3d.material(s3d.at(s3d.box("cab_top", 632, 716, 24), y=-10, z=1826), *CREAM))
    parts.append(s3d.material(s3d.at(s3d.box("cab_floor", 632, 716, 24), y=-10, z=0), *CREAM))

    # Dark front toggle-switch & register-lamp console panel (upper front)
    parts.append(s3d.material(s3d.at(s3d.box("console_panel", 632, 24, 560), y=-358, z=1240), *DARK))
    with s3d.facets(8):
        for i in range(6):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"reg_lamp_{i}", 28, 14), x=-200 + i * 80, y=-370, z=1660, rx=90), *LAMP))
    for i in range(8):
        parts.append(s3d.material(s3d.at(s3d.box(f"toggle_{i}", 18, 14, 44), x=-240 + i * 68, y=-370, z=1320), *DARK))

    # Lower vented door on revolute joint
    door = s3d.material(s3d.at(s3d.box("cab_door", 620, 24, 1200), y=-358, z=24), *CREAM)
    for i in range(6):
        vent = s3d.at(s3d.box(f"vent_{i}", 400, 40, 24), y=-358, z=200 + i * 90)
        door = s3d.cut(door, vent)
    door = s3d.material(door, *CREAM)
    handle = s3d.material(s3d.at(s3d.box("door_handle", 24, 30, 120), x=260, y=-370, z=600), *DARK)
    door = s3d.group("cab_door_group", door, handle)
    s3d.joint("cab_front_door", door, on=s3d.bbox(parts[2], "-X-Y-Z"), kind="revolute", axis="Z", range=(0, 100))
    parts.append(door)

    return s3d.assembly("tape_dec_minicomputer_cab", *parts)
