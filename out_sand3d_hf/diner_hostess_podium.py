"""Restaurant entrance walnut hostess podium with hinged rear door, ledger, and lamp."""
import sand3d as s3d

WALNUT = ("walnut", "#5B3A24")
BRASS = ("brass", "#D8A84E")
LEDGER_RED = ("leather", "#9E2A2B")


def build():
    parts = []
    # Brass kick strip at z=0..60 (620 x 520 x 60)
    parts.append(s3d.at(s3d.material(s3d.box("kick_strip", 620, 520, 60), *BRASS), z=0))

    # Hollowed walnut pedestal walls (z=60..1020)
    wall_l = s3d.at(s3d.material(s3d.box("wall_left", 24, 520, 960), *WALNUT), x=-298, z=60)
    wall_r = s3d.at(s3d.material(s3d.box("wall_right", 24, 520, 960), *WALNUT), x=298, z=60)
    wall_f = s3d.at(s3d.material(s3d.box("wall_front", 572, 24, 960), *WALNUT), y=-248, z=60)
    shelf_b = s3d.at(s3d.material(s3d.box("shelf_bottom", 572, 496, 24), *WALNUT), y=12, z=60)
    shelf_m = s3d.at(s3d.material(s3d.box("shelf_mid", 572, 470, 24), *WALNUT), z=540)
    parts.extend([wall_l, wall_r, wall_f, shelf_b, shelf_m])

    # Rear hinged door via `podium_door`
    door_leaf = s3d.at(s3d.material(s3d.box("rear_door_panel", 568, 24, 930), *WALNUT), y=236, z=86)
    door_handle = s3d.at(s3d.material(s3d.box("door_handle", 16, 16, 80), *BRASS), x=-220, y=250, z=520)
    door_group = s3d.group("podium_door_group", door_leaf, door_handle)
    parts.append(s3d.joint("podium_door", door_group, on=s3d.bbox(wall_r, "+X+Y"), kind="revolute", axis="Z", range=(0, 105)))

    # Sloped top reading desk (z=1020..1120) with lip bar
    parts.append(s3d.at(s3d.material(s3d.wedge("reading_desk", 620, 520, 100, top=20), *WALNUT), z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("desk_lip", 600, 20, 26), *WALNUT), y=-244, z=1024))

    # Open red leather reservation ledger & small brass lamp shade (max Z = 1160)
    parts.append(s3d.at(s3d.material(s3d.box("reservation_ledger", 280, 190, 18), *LEDGER_RED), x=-80, y=-30, z=1048))
    with s3d.facets(8):
        lamp_stem = s3d.material(s3d.cylinder("lamp_stem", 20, 66), *BRASS)
        lamp_shade = s3d.material(s3d.cone("lamp_shade", 96, 46, d2=44), *BRASS)
        parts.append(s3d.at(lamp_stem, x=190, y=180, z=1060))
        parts.append(s3d.at(lamp_shade, x=190, y=180, z=1114))

    return s3d.assembly("diner_hostess_podium", *parts)
