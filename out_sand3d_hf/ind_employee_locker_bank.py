"""3-column industrial steel factory employee locker bank with 3 hinged doors."""
import sand3d as s3d

GREY = ("painted_metal", "#6E767E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    for name, lx, ly in [
        ("leg_fl", -460, -220),
        ("leg_fr", 460, -220),
        ("leg_bl", -460, 220),
        ("leg_br", 460, 220),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 40, 40, 100), *GREY), x=lx, y=ly, z=0))

    floor = s3d.at(s3d.material(s3d.box("locker_floor", 960, 480, 24), *GREY), z=100)
    top = s3d.at(s3d.material(s3d.box("locker_top", 960, 480, 24), *GREY), z=1836)
    back = s3d.at(s3d.material(s3d.box("locker_back", 960, 24, 1712), *GREY), y=228, z=124)
    wall_l = s3d.at(s3d.material(s3d.box("locker_wall_l", 24, 456, 1712), *GREY), x=-468, y=-12, z=124)
    wall_r = s3d.at(s3d.material(s3d.box("locker_wall_r", 24, 456, 1712), *GREY), x=468, y=-12, z=124)
    div_1 = s3d.at(s3d.material(s3d.box("locker_divider_1", 20, 456, 1712), *GREY), x=-160, y=-12, z=124)
    div_2 = s3d.at(s3d.material(s3d.box("locker_divider_2", 20, 456, 1712), *GREY), x=160, y=-12, z=124)
    parts.extend([floor, top, back, wall_l, wall_r, div_1, div_2])

    for i, bx in enumerate((-314, 0, 314)):
        parts.append(s3d.at(s3d.material(s3d.box(f"hat_shelf_{i}", 286, 420, 18), *GREY), x=bx, y=10, z=1540))
        parts.append(s3d.at(s3d.material(s3d.box(f"coat_hook_{i}", 16, 48, 24), *CHROME), x=bx, y=194, z=1420))

    door_specs = [
        ("locker_door_1", -314, wall_l),
        ("locker_door_2", 0, div_1),
        ("locker_door_3", 314, div_2),
    ]
    doors = []
    for jname, dx, anchor_part in door_specs:
        panel = s3d.at(s3d.material(s3d.box(f"{jname}_panel", 290, 18, 1704), *GREY), x=dx, y=-222, z=128)
        latch = s3d.at(s3d.material(s3d.box(f"{jname}_latch", 28, 14, 110), *CHROME), x=dx + 106, y=-233, z=960)
        louver_top = s3d.at(s3d.material(s3d.box(f"{jname}_louver_t", 190, 12, 64), *GREY), x=dx, y=-228, z=1620)
        louver_bot = s3d.at(s3d.material(s3d.box(f"{jname}_louver_b", 190, 12, 64), *GREY), x=dx, y=-228, z=260)
        dgroup = s3d.group(f"{jname}_group", panel, latch, louver_top, louver_bot)
        s3d.joint(jname, dgroup, on=s3d.bbox(anchor_part, "-Y-Z"), kind="revolute", axis="-Z", range=(0, 110))
        doors.append(dgroup)

    return s3d.assembly("ind_employee_locker_bank", *parts, *doors)
