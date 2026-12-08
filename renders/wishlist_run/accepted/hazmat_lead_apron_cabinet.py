"""Heavy steel lead-apron storage locker with twin louvered doors."""
import sand3d as s3d

CAB = ("painted_metal", "#7C8288")
STEEL = ("steel", "#5C6268")
DARK = ("painted_metal", "#2A2E33")
CHROME = ("chrome", "#CFD6DC")


def _door_leaf(prefix, hinge_x, sign):
    panel = s3d.at(s3d.material(s3d.box(f"{prefix}_panel", 420, 24, 1560), *STEEL), x=hinge_x, y=-228, z=140)
    parts = [panel]
    for i in range(5):
        parts.append(s3d.at(s3d.material(s3d.box(f"{prefix}_louver_{i}", 320, 14, 22), *DARK), x=hinge_x, y=-242, z=920 + i * 90))
    hx = hinge_x - sign * 150
    parts.append(s3d.at(s3d.material(s3d.box(f"{prefix}_handle", 24, 24, 120), *CHROME), x=hx, y=-248, z=780))
    return s3d.group(f"{prefix}_group", *parts)


def build():
    plinth = s3d.at(s3d.material(s3d.box("locker_plinth", 920, 480, 80), *DARK), z=0)
    back = s3d.at(s3d.material(s3d.box("locker_back", 920, 24, 1770), *CAB), y=228, z=80)
    side_l = s3d.at(s3d.material(s3d.box("locker_side_l", 24, 456, 1770), *CAB), x=-448, z=80)
    side_r = s3d.at(s3d.material(s3d.box("locker_side_r", 24, 456, 1770), *CAB), x=448, z=80)
    top = s3d.at(s3d.material(s3d.box("locker_top", 872, 456, 24), *CAB), z=1826)
    rail = s3d.at(s3d.material(s3d.box("interior_hanger_rail", 872, 24, 24), *CHROME), y=120, z=1560)

    door_l = _door_leaf("apron_door_l", -218, 1)
    door_r = _door_leaf("apron_door_r", 218, -1)

    s3d.joint("apron_door_l", door_l, on=s3d.bbox(side_l, "+X-Y"), kind="revolute", axis="Z", range=(0, 105))
    s3d.joint("apron_door_r", door_r, on=s3d.bbox(side_r, "-X-Y"), kind="revolute", axis="Z", range=(0, 105))

    return s3d.assembly("hazmat_lead_apron_cabinet", plinth, back, side_l, side_r, top, rail, door_l, door_r)
