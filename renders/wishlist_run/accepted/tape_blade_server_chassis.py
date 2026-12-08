"""Enclosed 19-inch server rack cabinet with hinged mesh door and blade sleds."""
import sand3d as s3d

BLACK = ("painted_metal", "#222428")
ALU = ("aluminium", "#969CA2")
LED = ("light", "#38A8FF")

W, D, H = 620, 880, 1980


def build():
    parts = []
    # Enclosure shell (open front)
    bot = s3d.at(s3d.material(s3d.box("rack_bottom", W, D, 40), *BLACK), z=0)
    top = s3d.at(s3d.material(s3d.box("rack_top", W, D, 40), *BLACK), z=H - 40)
    back = s3d.at(s3d.material(s3d.box("rack_back", W - 40, 40, H - 80), *BLACK), y=D / 2 - 20, z=40)
    side_l = s3d.at(s3d.material(s3d.box("rack_side_l", 40, D - 40, H - 80), *BLACK), x=-(W / 2 - 20), z=40)
    side_r = s3d.at(s3d.material(s3d.box("rack_side_r", 40, D - 40, H - 80), *BLACK), x=(W / 2 - 20), z=40)
    parts += [bot, top, back, side_l, side_r]

    # Internal aluminium blade sleds with activity LEDs
    for i in range(6):
        z0 = 220 + i * 260
        sled = s3d.at(s3d.material(s3d.box(f"blade_sled_{i}", W - 120, D - 160, 120), *ALU), y=20, z=z0)
        led = s3d.at(s3d.material(s3d.box(f"activity_led_{i}", 24, 16, 24), *LED), x=-W / 2 + 120, y=-D / 2 + 90, z=z0 + 48)
        parts += [sled, led]

    # Perforated front mesh door on revolute joint
    door_frame = s3d.at(s3d.material(s3d.box("rack_door_frame", W - 40, 30, H - 80), *BLACK), y=-D / 2 + 15, z=40)
    door_cav = s3d.at(s3d.box("door_cav", W - 120, 60, H - 200), y=-D / 2 + 15, z=100)
    door_frame = s3d.cut(door_frame, door_cav)
    mesh = s3d.at(s3d.material(s3d.box("door_mesh", W - 120, 12, H - 200), *ALU), y=-D / 2 + 15, z=100)
    handle = s3d.at(s3d.material(s3d.box("door_handle", 24, 24, 160), *ALU), x=W / 2 - 80, y=-D / 2 + 15, z=H / 2 - 80)
    door_grp = s3d.group("rack_door_group", door_frame, mesh, handle)
    s3d.joint("rack_mesh_door", door_grp, on=s3d.bbox(side_l, "-X-Y-Z"), kind="revolute", axis="Z", range=(0, 105))
    parts.append(door_grp)

    return s3d.assembly("tape_blade_server_chassis", *parts)
