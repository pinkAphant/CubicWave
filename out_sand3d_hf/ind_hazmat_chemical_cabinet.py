"""OSHA safety-yellow flammable and hazardous chemical storage steel cabinet."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E8BA1E")
CRIMSON = ("painted_metal", "#C42824")
GALV = ("brushed_steel", "#B8C0C8")
CHROME = ("chrome", "#CFD6DC")


def build():
    floor = s3d.at(s3d.material(s3d.box("cab_floor", 1100, 480, 36), *YELLOW), z=0)
    top = s3d.at(s3d.material(s3d.box("cab_top", 1100, 480, 36), *YELLOW), z=1624)
    back = s3d.at(s3d.material(s3d.box("cab_back", 1100, 32, 1588), *YELLOW), y=224, z=36)
    wall_l = s3d.at(s3d.material(s3d.box("cab_wall_l", 32, 448, 1588), *YELLOW), x=-534, y=-16, z=36)
    wall_r = s3d.at(s3d.material(s3d.box("cab_wall_r", 32, 448, 1588), *YELLOW), x=534, y=-16, z=36)
    parts = [floor, top, back, wall_l, wall_r]

    with s3d.facets(10):
        vent_l = s3d.at(s3d.material(s3d.cylinder("vent_bung_l", 76, 16), *GALV), x=-552, y=0, z=1320, ry=90)
        vent_r = s3d.at(s3d.material(s3d.cylinder("vent_bung_r", 76, 16), *GALV), x=536, y=0, z=360, ry=90)
        parts.extend([vent_l, vent_r])

    for i, sz in enumerate((420, 820, 1220)):
        parts.append(s3d.at(s3d.material(s3d.box(f"galv_shelf_{i}", 1020, 400, 20), *GALV), y=10, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box(f"safety_can_{i}", 180, 180, 240), *CRIMSON), x=-240, y=10, z=sz + 20))
        parts.append(s3d.at(s3d.material(s3d.box(f"solvent_tin_{i}", 140, 110, 210), *GALV), x=180, y=10, z=sz + 20))

    dl_panel = s3d.at(s3d.material(s3d.box("door_l_panel", 514, 24, 1576), *YELLOW), x=-259, y=-222, z=42)
    dl_band = s3d.at(s3d.material(s3d.box("door_l_flammable_band", 506, 12, 180), *CRIMSON), x=-259, y=-232, z=960)
    dl_group = s3d.group("hazmat_door_l_group", dl_panel, dl_band)

    dr_panel = s3d.at(s3d.material(s3d.box("door_r_panel", 514, 24, 1576), *YELLOW), x=259, y=-222, z=42)
    dr_band = s3d.at(s3d.material(s3d.box("door_r_flammable_band", 506, 12, 180), *CRIMSON), x=259, y=-232, z=960)
    dr_latch = s3d.at(s3d.material(s3d.box("door_r_paddle_latch", 44, 14, 110), *CHROME), x=48, y=-233, z=780)
    dr_group = s3d.group("hazmat_door_r_group", dr_panel, dr_band, dr_latch)

    s3d.joint("hazmat_door_l", dl_group, on=s3d.bbox(wall_l, "-Y-Z"), kind="revolute", axis="-Z", range=(0, 110))
    s3d.joint("hazmat_door_r", dr_group, on=s3d.bbox(wall_r, "-Y-Z"), kind="revolute", axis="Z", range=(0, 110))

    return s3d.assembly("ind_hazmat_chemical_cabinet", *parts, dl_group, dr_group)
